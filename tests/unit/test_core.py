"""Unit contracts cover batching, error classification, validation and bounded async IO."""

import asyncio
import threading
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace
from unittest.mock import Mock

import numpy as np
import pandas as pd
import pyarrow as pa
import pytest
from pydantic import SecretStr, ValidationError

from ai_fabric import (
    AmbiguousWriteError,
    AsyncFabricClient,
    ClosedError,
    Document,
    FabricClient,
    FabricConfig,
    FeatureEvent,
    QueryError,
    QueueFullError,
    TenantError,
)
from ai_fabric.config import identifier
from ai_fabric.schema import statements
from ai_fabric.types import QueryResult


@pytest.fixture
def transport() -> Mock:
    driver = Mock()
    driver.query.return_value = SimpleNamespace(column_names=["answer"], result_rows=[[42]])
    return driver


@pytest.fixture
def fake(transport: Mock) -> FabricClient:
    return FabricClient(
        FabricConfig(dimensions=3, model_version="test", batch_size=2), transport=transport
    )


def document(**updates: object) -> Document:
    values = {
        "tenant_id": "demo",
        "document_id": "d1",
        "text": "Synthetic sample",
        "embedding": [1, 0, 0],
        "model_version": "test",
    }
    return Document.model_validate(values | updates)


def test_config_bounds_tls_redaction_and_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    secret = "synthetic-test-only-password"
    config = FabricConfig(password=SecretStr(secret))
    assert secret not in str(config)
    assert secret not in config.model_dump_json()
    for values in (
        {"database": "db;DROP TABLE data"},
        {"max_concurrency": 0},
        {"queue_capacity": 0},
        {"batch_size": 0},
        {"dimensions": 0},
        {"host": "external.example", "secure": False},
    ):
        with pytest.raises(ValidationError):
            FabricConfig.model_validate(values)
    assert FabricConfig(host="external.example", secure=True).secure
    monkeypatch.setenv("FABRIC_DIMENSIONS", "3")
    monkeypatch.setenv("FABRIC_SECURE", "true")
    assert FabricConfig.from_env().dimensions == 3
    assert FabricConfig.from_env().secure
    assert identifier("safe_123") == "safe_123"
    with pytest.raises(ValueError):
        identifier("a.b")


def test_query_parameters_and_close(fake: FabricClient, transport: Mock) -> None:
    with fake as scoped:
        result = scoped.query("SELECT {value:UInt64}", {"value": 42})
    assert result.dictionaries() == [{"answer": 42}]
    assert result.query_id
    assert transport.query.call_args.kwargs["parameters"] == {"value": 42}
    fake.close()
    transport.close.assert_called_once()
    with pytest.raises(ClosedError):
        fake.query("SELECT 1")
    with pytest.raises(ClosedError):
        fake.__enter__()
    with pytest.raises(ClosedError):
        fake.insert_rows("data", [], column_names=["x"])
    with pytest.raises(ClosedError):
        fake.command("CREATE TABLE x")


def test_query_retry_only_transient_reads(
    fake: FabricClient, transport: Mock, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("ai_fabric.client.time.sleep", lambda _: None)
    result = transport.query.return_value
    transport.query.side_effect = [ConnectionError("private upstream detail"), result]
    assert fake.query("SELECT 42").rows == ((42,),)
    assert transport.query.call_count == 2
    transport.query.reset_mock()
    transport.query.side_effect = ValueError("private upstream detail")
    with pytest.raises(QueryError) as failure:
        fake.query("SELECT 42")
    assert "private upstream detail" not in str(failure.value)
    assert failure.value.query_id
    assert transport.query.call_count == 1
    transport.query.reset_mock()
    transport.query.side_effect = TimeoutError("private upstream detail")
    with pytest.raises(QueryError, match="deadline"):
        fake.query("SELECT 42")
    assert transport.query.call_count == fake.config.read_retries + 1
    with pytest.raises(ValueError, match="read statements"):
        fake.query("INSERT INTO data VALUES (1)")


def test_connection_failure_redacts_driver_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "ai_fabric.client.clickhouse_connect.get_client",
        Mock(side_effect=RuntimeError("private credential in driver error")),
    )
    with pytest.raises(QueryError) as failure:
        FabricClient(FabricConfig())
    assert str(failure.value) == "database connection failed"


def test_deadline_stops_retry(transport: Mock, monkeypatch: pytest.MonkeyPatch) -> None:
    fake = FabricClient(FabricConfig(timeout=1), transport=transport)
    transport.query.side_effect = TimeoutError("upstream detail")
    times = iter([0.0, 0.0, 2.0])
    monkeypatch.setattr("ai_fabric.client.time.monotonic", lambda: next(times, 2.0))
    with pytest.raises(QueryError):
        fake.query("SELECT 1")
    assert transport.query.call_count == 1


def test_bounded_streaming_batches_and_partial_failure(fake: FabricClient, transport: Mock) -> None:
    seen: list[list[list[int]]] = []
    transport.insert.side_effect = lambda table, batch, **kw: seen.append(
        [list(row) for row in batch]
    )
    receipt = fake.insert_rows("data", ([i] for i in range(5)), column_names=["n"])
    assert seen == [[[0], [1]], [[2], [3]], [[4]]]
    assert receipt.rows == 5 and receipt.batches == 3
    assert len(set(receipt.query_ids)) == 3
    assert fake.insert_rows("data", [], column_names=["n"]).rows == 0
    transport.insert.side_effect = [None, TimeoutError("private payload")]
    transport.insert.reset_mock()
    with pytest.raises(AmbiguousWriteError, match="2 earlier rows acknowledged") as failure:
        fake.insert_rows("data", [[1], [2], [3], [4]], column_names=["n"])
    assert "private payload" not in str(failure.value)
    assert transport.insert.call_count == 2


@pytest.mark.parametrize(
    "table,columns,rows",
    [
        ("data;DROP", ["x"], [[1]]),
        ("data", ["x bad"], [[1]]),
        ("data", [], []),
        ("data", ["x"], [[1, 2]]),
    ],
)
def test_insert_boundary_validation(
    fake: FabricClient, table: str, columns: list[str], rows: list[list[int]]
) -> None:
    with pytest.raises(ValueError):
        fake.insert_rows(table, rows, column_names=columns)


def test_command_ambiguity_and_schema(fake: FabricClient, transport: Mock) -> None:
    fake.initialize_schema()
    assert transport.command.call_count == 3
    transport.command.reset_mock()
    transport.command.side_effect = ConnectionError("private admin credential")
    with pytest.raises(AmbiguousWriteError) as failure:
        fake.command("CREATE TABLE test")
    assert "private" not in str(failure.value)
    transport.command.assert_called_once()
    with pytest.raises(ValueError):
        statements("bad;sql")


def test_conversion_preserves_nulls(fake: FabricClient, transport: Mock) -> None:
    batches = []
    transport.insert.side_effect = lambda table, batch, **kw: batches.extend(
        [list(r) for r in batch]
    )
    fake.insert_dataframe("data", pd.DataFrame({"x": [1.0, None], "t": [pd.NaT, pd.NaT]}))
    assert batches == [[1.0, None], [None, None]]
    batches.clear()
    fake.insert_numpy("data", np.array([[1, 2], [3, 4]]), column_names=["a", "b"])
    assert batches == [[1, 2], [3, 4]]
    with pytest.raises(ValueError):
        fake.insert_numpy("data", np.array([1, 2]), column_names=["a"])
    batches.clear()
    fake.insert_arrow("data", pa.table({"n": [1, None], "v": [[1, 2], None]}))
    assert batches == [[1, [1, 2]], [None, None]]


def test_scope_model_and_vector_guards(fake: FabricClient, transport: Mock) -> None:
    for vector in ([0, 0, 0], [float("inf"), 0, 1], [float("nan"), 1, 0]):
        with pytest.raises(ValidationError):
            document(embedding=vector)
        with pytest.raises(ValueError):
            fake.search_vectors(vector)
    with pytest.raises(ValueError, match="dimension"):
        fake.insert_documents([document(embedding=[1, 0])])
    with pytest.raises(TenantError):
        fake.insert_documents([document(tenant_id="other")])
    with pytest.raises(ValueError, match="model"):
        fake.insert_documents([document(model_version="other")])
    for k in (0, 101):
        with pytest.raises(ValueError):
            fake.search_vectors([1, 0, 0], k=k)
    transport.query.return_value = SimpleNamespace(column_names=[], result_rows=[])
    assert fake.search_vectors([1, 0, 0], metadata={"x' OR 1=1": "secret-value"}) == []
    call = transport.query.call_args
    assert "secret-value" not in call.args[0]
    assert call.kwargs["parameters"]["tenant"] == "demo"
    assert call.kwargs["parameters"]["key0"] == "x' OR 1=1"
    fake.delete_documents([])
    transport.command.assert_not_called()
    fake.delete_documents(["d1"])
    assert transport.command.call_args.kwargs["parameters"]["tenant"] == "demo"


def test_aware_timestamp_and_feature_scope(fake: FabricClient) -> None:
    with pytest.raises(ValidationError):
        document(ingested_at=datetime(2025, 1, 1))
    now = datetime.now(UTC)
    event = FeatureEvent(
        tenant_id="other",
        entity_id="e",
        feature_name="x",
        value=1,
        event_time=now,
        available_at=now,
    )
    with pytest.raises(TenantError):
        fake.insert_features([event])
    with pytest.raises(ValidationError):
        FeatureEvent.model_validate(event.model_dump() | {"event_time": now.replace(tzinfo=None)})
    assert document(ingested_at=now).ingested_at == now
    with pytest.raises(ValueError):
        fake.get_features_as_of("e", ["x"], at=now.replace(tzinfo=None))
    with pytest.raises(ValueError):
        fake.get_features_as_of("e", ["x"], at=now, max_age_seconds=-1)


def test_feature_missing_and_freshness(fake: FabricClient, transport: Mock) -> None:
    now = datetime.now(UTC)
    transport.query.return_value = SimpleNamespace(
        column_names=["feature_name", "value", "event_time", "available_at"],
        result_rows=[["x", 3.0, now - timedelta(hours=2), now - timedelta(hours=1)]],
    )
    rows = fake.get_features_as_of("e", ["x", "missing"], at=now, max_age_seconds=60)
    assert rows[0].value == 3.0 and rows[0].stale
    assert rows[1].value is None and not rows[1].stale
    assert transport.query.call_args.kwargs["parameters"]["available"] == now


async def test_async_queue_cancellation_retains_slot_and_drains() -> None:
    started, release = threading.Event(), threading.Event()
    driver = Mock()
    active = 0
    peak = 0
    lock = threading.Lock()

    def blocking(*args: object, **kwargs: object) -> QueryResult:
        nonlocal active, peak
        with lock:
            active += 1
            peak = max(peak, active)
        started.set()
        assert release.wait(5), "test release event timed out"
        with lock:
            active -= 1
        return QueryResult(columns=("n",), rows=((1,),), query_id="synthetic")

    driver.query.side_effect = blocking
    config = FabricConfig(max_concurrency=1, queue_capacity=1)
    async with AsyncFabricClient(config, client=driver) as client:
        first = asyncio.create_task(client.query("SELECT 1"))
        assert await asyncio.to_thread(started.wait, 3)
        second = asyncio.create_task(client.query("SELECT 1"))
        await asyncio.sleep(0)
        with pytest.raises(QueueFullError):
            await client.query("SELECT 1")
        first.cancel()
        with pytest.raises(asyncio.CancelledError):
            await first
        with pytest.raises(QueueFullError):
            await client.query("SELECT 1")
        shutdown = asyncio.create_task(client.close())
        await asyncio.sleep(0)
        assert not shutdown.done()
        release.set()
        assert (await second).rows == ((1,),)
        await shutdown
        await client.close()
    assert peak == 1
    driver.close.assert_called_once()
    with pytest.raises(ClosedError):
        await client.query("SELECT 1")


async def test_async_unopened_and_failure_cleanup() -> None:
    client = AsyncFabricClient(FabricConfig())
    with pytest.raises(ClosedError):
        await client.query("SELECT 1")
    await client.close()
    driver = Mock()
    driver.query.side_effect = QueryError("safe failure")
    async with AsyncFabricClient(FabricConfig(), client=driver) as scoped:
        with pytest.raises(QueryError):
            await scoped.query("SELECT 1")
        driver.insert_rows.return_value = "receipt"
        assert await scoped.insert_rows("x", [[1]], column_names=["v"]) == "receipt"
        driver.insert_documents.return_value = "documents"
        assert await scoped.insert_documents([]) == "documents"
        driver.search_vectors.return_value = []
        assert await scoped.search_vectors([1]) == []


async def test_async_constructor_failure_shuts_down_executor(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        "ai_fabric.concurrency.FabricClient",
        Mock(side_effect=QueryError("safe connection failure")),
    )
    client = AsyncFabricClient(FabricConfig())
    shutdown = Mock(wraps=client._executor.shutdown)
    monkeypatch.setattr(client._executor, "shutdown", shutdown)
    try:
        with pytest.raises(QueryError, match="safe connection failure"):
            await client.__aenter__()
        shutdown.assert_called_once()
    finally:
        if not shutdown.called:
            await client.close()


async def test_async_cancelled_startup_closes_late_connection(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    started, release = threading.Event(), threading.Event()
    initialized = Mock()

    def connect(*args: object) -> Mock:
        started.set()
        assert release.wait(5), "startup test release event timed out"
        return initialized

    monkeypatch.setattr("ai_fabric.concurrency.FabricClient", connect)
    client = AsyncFabricClient(FabricConfig())
    entering = asyncio.create_task(client.__aenter__())
    try:
        assert await asyncio.to_thread(started.wait, 3)
        entering.cancel()
        await asyncio.sleep(0)
        assert not entering.done()
    finally:
        release.set()
    with pytest.raises(asyncio.CancelledError):
        await entering
    initialized.close.assert_called_once()
    with pytest.raises(ClosedError):
        await client.__aenter__()
    await client.close()
