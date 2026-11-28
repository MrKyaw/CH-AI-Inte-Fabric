"""Real service acceptance tests; never infer database behavior from test doubles."""

import asyncio
import socket
import time
from datetime import UTC, datetime, timedelta
from uuid import uuid4

import numpy as np
import pandas as pd
import pyarrow as pa
import pytest

from ai_fabric import (
    AsyncFabricClient,
    Document,
    FabricClient,
    FabricConfig,
    FeatureEvent,
    QueryError,
    TenantError,
)

pytestmark = pytest.mark.integration


def make_document(tenant: str, document_id: str, vector: list[float], **values: object) -> Document:
    return Document.model_validate(
        {
            "tenant_id": tenant,
            "document_id": document_id,
            "text": "Source " + document_id,
            "embedding": vector,
            "model_version": "test",
        }
        | values
    )


def test_typed_parameters_conversion_and_null_round_trip(client: FabricClient) -> None:
    client.command("""CREATE TABLE conversion (
        id UInt64, amount Nullable(Float64), timestamp Nullable(DateTime64(6, 'UTC')),
        values Array(Int64)) ENGINE=MergeTree ORDER BY id""")
    instant = datetime(2025, 2, 3, 4, 5, 6, 123456, tzinfo=UTC)
    receipt = client.insert_dataframe(
        "conversion",
        pd.DataFrame(
            {
                "id": [1, 2],
                "amount": [1.25, None],
                "timestamp": [instant, pd.NaT],
                "values": [[1, 2], []],
            }
        ),
    )
    assert receipt.rows == 2 and receipt.batches == 1
    client.insert_arrow(
        "conversion",
        pa.table(
            {
                "id": pa.array([3], type=pa.uint64()),
                "amount": [None],
                "timestamp": pa.array([instant], type=pa.timestamp("us", tz="UTC")),
                "values": [[3]],
            }
        ),
    )
    rows = client.query(
        "SELECT * FROM conversion WHERE id >= {minimum:UInt64} ORDER BY id", {"minimum": 1}
    ).dictionaries()
    assert rows[0] == {"id": 1, "amount": 1.25, "timestamp": instant, "values": [1, 2]}
    assert rows[1] == {"id": 2, "amount": None, "timestamp": None, "values": []}
    assert rows[2]["amount"] is None and rows[2]["timestamp"] == instant
    client.command("CREATE TABLE numeric (a Int64,b Int64) ENGINE=MergeTree ORDER BY a")
    client.insert_numpy("numeric", np.array([[1, 2], [3, 4]]), column_names=["a", "b"])
    assert client.query("SELECT * FROM numeric ORDER BY a").rows == ((1, 2), (3, 4))
    assert (
        client.query("SELECT {payload:String}", {"payload": "'; DROP TABLE numeric; --"}).rows[0][0]
        == "'; DROP TABLE numeric; --"
    )


def test_exact_retrieval_filter_scope_version_and_delete(client: FabricClient) -> None:
    tenant = client.config.tenant_id
    client.insert_documents(
        [
            make_document(tenant, "a", [1, 0, 0], metadata={"category": "sdk"}),
            make_document(tenant, "b", [0, 1, 0], metadata={"category": "stream"}),
        ]
    )
    with FabricClient(client.config.model_copy(update={"tenant_id": "other"})) as other:
        other.insert_documents([make_document("other", "private", [1, 0, 0])])
    hits = client.search_vectors([1, 0, 0], k=2)
    assert [hit.document.document_id for hit in hits] == ["a", "b"]
    assert hits[0].score == pytest.approx(1)
    assert hits[1].score == pytest.approx(0)
    assert [
        h.document.document_id
        for h in client.search_vectors([1, 0, 0], metadata={"category": "stream"})
    ] == ["b"]
    assert client.search_vectors([1, 0, 0], metadata={"category": "' OR 1=1 --"}) == []
    client.insert_documents([make_document(tenant, "a", [0, 0, 1], version=2, text="updated")])
    assert sum(h.document.document_id == "a" for h in client.search_vectors([0, 0, 1])) == 1
    assert client.search_vectors([0, 0, 1])[0].document.text == "updated"
    with pytest.raises(TenantError):
        client.insert_documents([make_document("other", "cross-tenant", [1, 0, 0])])
    client.delete_documents(["a"])
    assert [h.document.document_id for h in client.search_vectors([1, 0, 0])] == ["b"]


def test_point_in_time_features_do_not_leak_future_availability(client: FabricClient) -> None:
    tenant = client.config.tenant_id
    at = datetime(2025, 1, 10, tzinfo=UTC)
    common = {"tenant_id": tenant, "entity_id": "e", "feature_name": "count"}
    events = [
        FeatureEvent(
            **common,
            value=1,
            event_time=at - timedelta(days=2),
            available_at=at - timedelta(days=1),
            event_id="stable-1",
        ),
        FeatureEvent(
            **common,
            value=999,
            event_time=at - timedelta(hours=1),
            available_at=at + timedelta(days=1),
            event_id="late",
        ),
        FeatureEvent(
            **common,
            value=888,
            event_time=at + timedelta(hours=1),
            available_at=at - timedelta(hours=1),
            event_id="future-event",
        ),
    ]
    client.insert_features(events)
    client.insert_features([events[0]])
    values = client.get_features_as_of("e", ["count", "absent"], at=at, max_age_seconds=3600)
    assert values[0].value == 1 and values[0].stale
    assert values[1].value is None and values[1].event_time is None
    assert (
        client.get_features_as_of("e", ["count"], at=at, available_at=at + timedelta(days=2))[
            0
        ].value
        == 999
    )
    with FabricClient(client.config.model_copy(update={"tenant_id": "other"})) as other:
        assert other.get_features_as_of("e", ["count"], at=at)[0].value is None


async def test_async_real_round_trip_and_concurrent_reads(client: FabricClient) -> None:
    async with AsyncFabricClient(client.config) as asynchronous:
        values = await asyncio.gather(
            *(asynchronous.query("SELECT {n:UInt64}", {"n": i}) for i in range(8))
        )
        assert [row.rows[0][0] for row in values] == list(range(8))
        receipt = await asynchronous.insert_documents(
            [make_document(client.config.tenant_id, "async", [1, 0, 0])]
        )
        assert receipt.rows == 1
        assert (await asynchronous.search_vectors([1, 0, 0]))[0].document.document_id == "async"


def test_database_denies_unprivileged_write_and_cross_tenant_reads(client: FabricClient) -> None:
    """Database row policies enforce isolation even when a caller bypasses SDK filters."""
    tenant = "policy_demo"
    with FabricClient(client.config.model_copy(update={"tenant_id": tenant})) as allowed:
        allowed.insert_documents([make_document(tenant, "allowed", [1, 0, 0])])
    with FabricClient(client.config.model_copy(update={"tenant_id": "other"})) as other:
        other.insert_documents([make_document("other", "denied", [1, 0, 0])])
    username = "test_reader_" + uuid4().hex
    policy = "tenant_policy_" + uuid4().hex
    database = client.config.database
    client.command(f"CREATE USER {username} IDENTIFIED WITH no_password")
    try:
        client.command(f"GRANT SELECT ON {database}.documents TO {username}")
        # Policy DDL persists its expression: a bound query parameter would remain in the AST.
        client.command(
            f"CREATE ROW POLICY {policy} ON {database}.documents "
            "USING tenant_id = 'policy_demo' TO " + username,
        )
        with FabricClient(client.config.model_copy(update={"username": username})) as reader:
            assert reader.query("SELECT document_id FROM documents").rows == (("allowed",),)
            with pytest.raises(QueryError):
                reader.query("SELECT * FROM feature_events")
        # No grant for INSERT is present; use driver for an explicit permission rejection.
        import clickhouse_connect
        from clickhouse_connect.driver.exceptions import DatabaseError

        raw = clickhouse_connect.get_client(
            host=client.config.host,
            port=client.config.port,
            username=username,
            password="",
            database=database,
        )
        try:
            with pytest.raises(DatabaseError):
                raw.command("INSERT INTO documents (tenant_id) VALUES ('demo')")
        finally:
            raw.close()
    finally:
        client.command(f"DROP USER {username}")


def test_real_read_timeout_is_bounded_and_redacted(client: FabricClient) -> None:
    scoped_config = client.config.model_copy(
        update={"timeout": 1, "connect_timeout": 1, "read_retries": 0}
    )
    with FabricClient(scoped_config) as bounded:
        started = time.monotonic()
        with pytest.raises(QueryError) as failure:
            bounded.query("SELECT sleep(2)")
        elapsed = time.monotonic() - started
    assert elapsed < 5, f"one-second read budget exceeded bounded failure window: {elapsed:.2f}s"
    assert failure.value.query_id
    assert "sleep" not in str(failure.value)
    assert "SELECT" not in str(failure.value)


def test_unavailable_reserved_endpoint_has_bounded_safe_failure() -> None:
    # Reserving without listen prevents accidental contact with an unrelated local service.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as reserved:
        reserved.bind(("127.0.0.1", 0))
        port = reserved.getsockname()[1]
        config = FabricConfig.from_env().model_copy(
            update={
                "host": "127.0.0.1",
                "port": port,
                "database": "default",
                "connect_timeout": 1,
                "timeout": 1,
                "read_retries": 0,
            }
        )
        started = time.monotonic()
        with pytest.raises(QueryError) as failure:
            FabricClient(config)
        elapsed = time.monotonic() - started
    assert elapsed < 5, f"unavailable endpoint exceeded bounded failure window: {elapsed:.2f}s"
    assert str(failure.value) == "database connection failed"
    assert str(port) not in str(failure.value)
