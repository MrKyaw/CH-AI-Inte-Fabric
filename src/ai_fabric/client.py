"""Synchronous facade with explicit scope, bounded writes, and safe read retries."""

import math
import random
import time
from collections.abc import Iterable, Sequence
from datetime import UTC, datetime
from typing import Any, Self
from uuid import uuid4

import clickhouse_connect
from clickhouse_connect.driver.exceptions import OperationalError

from ai_fabric.config import FabricConfig, identifier
from ai_fabric.errors import AmbiguousWriteError, ClosedError, QueryError, TenantError
from ai_fabric.schema import statements
from ai_fabric.telemetry import batch_rows, operation
from ai_fabric.types import (
    Document,
    FeatureEvent,
    FeatureValue,
    InsertReceipt,
    QueryResult,
    SearchHit,
)


class FabricClient:
    """Trusted SQL SDK. HTTP users receive constrained domain endpoints instead."""

    def __init__(self, config: FabricConfig, *, transport: Any = None) -> None:
        self.config = config
        self._closed = False
        try:
            self._transport = transport or clickhouse_connect.get_client(
                host=config.host,
                port=config.port,
                username=config.username,
                password=config.password.get_secret_value(),
                database=config.database,
                secure=config.secure,
                verify=True,
                connect_timeout=config.connect_timeout,
                send_receive_timeout=config.timeout,
                query_retries=0,
                autogenerate_session_id=False,
                settings={
                    "max_execution_time": config.timeout,
                    "async_insert": 0,
                    "max_threads": config.max_query_threads,
                    "max_insert_threads": 1,
                },
            )
        except Exception:
            raise QueryError("database connection failed") from None

    def __enter__(self) -> Self:
        self._ensure_open()
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def _ensure_open(self) -> None:
        if self._closed:
            raise ClosedError("client is closed")

    def close(self) -> None:
        if not self._closed:
            self._closed = True
            self._transport.close()

    def query(self, sql: str, parameters: dict[str, Any] | None = None) -> QueryResult:
        """Execute a read; administrative statements use command(), never read retries."""
        self._ensure_open()
        if not sql.lstrip().upper().startswith(("SELECT ", "SELECT\n", "EXPLAIN ")):
            raise ValueError("query accepts read statements; use command for administrative SQL")
        query_id = str(uuid4())
        deadline = time.monotonic() + self.config.timeout
        with operation("query"):
            for attempt in range(self.config.read_retries + 1):
                try:
                    result = self._transport.query(
                        sql,
                        parameters=parameters,
                        tz_mode="aware",
                        settings={
                            "query_id": query_id,
                            "max_execution_time": max(1, int(deadline - time.monotonic())),
                        },
                    )
                    return QueryResult(
                        columns=tuple(result.column_names),
                        rows=tuple(tuple(row) for row in result.result_rows),
                        query_id=query_id,
                    )
                except (OperationalError, ConnectionError, TimeoutError):
                    remaining = deadline - time.monotonic()
                    delay = min(
                        0.1 * 2**attempt + random.SystemRandom().uniform(0, 0.05), max(0, remaining)
                    )
                    if attempt == self.config.read_retries or remaining <= delay:
                        raise QueryError(
                            "read failed or deadline exceeded", query_id=query_id
                        ) from None
                    time.sleep(delay)
                except Exception:
                    raise QueryError("read rejected by database", query_id=query_id) from None
        raise AssertionError("unreachable")

    def command(self, sql: str, parameters: dict[str, Any] | None = None) -> None:
        """Administrative operation with no automatic retry after transmission."""
        self._ensure_open()
        query_id = str(uuid4())
        with operation("command"):
            try:
                self._transport.command(sql, parameters=parameters, settings={"query_id": query_id})
            except Exception:
                raise AmbiguousWriteError("command outcome unknown", query_id=query_id) from None

    def initialize_schema(self) -> None:
        for sql in statements(self.config.database):
            self.command(sql)

    def insert_rows(
        self, table: str, rows: Iterable[Sequence[Any]], *, column_names: Sequence[str]
    ) -> InsertReceipt:
        """Consume only one bounded batch at a time; never automatically replay writes."""
        self._ensure_open()
        table = identifier(table)
        columns = [identifier(name) for name in column_names]
        if not columns:
            raise ValueError("column_names cannot be empty")
        count, batches = 0, 0
        query_ids: list[str] = []
        batch: list[list[Any]] = []

        def flush() -> None:
            nonlocal count, batches
            query_id = str(uuid4())
            try:
                with operation("insert"):
                    self._transport.insert(
                        table,
                        batch,
                        column_names=columns,
                        settings={"query_id": query_id, "async_insert": 0},
                    )
            except Exception:
                raise AmbiguousWriteError(
                    f"batch outcome unknown; {count} earlier rows acknowledged", query_id=query_id
                ) from None
            count += len(batch)
            batches += 1
            query_ids.append(query_id)
            batch_rows.record(len(batch))
            batch.clear()

        for row in rows:
            if len(row) != len(columns):
                raise ValueError(f"row width mismatch; {count} earlier rows acknowledged")
            batch.append(list(row))
            if len(batch) == self.config.batch_size:
                flush()
        if batch:
            flush()
        return InsertReceipt(rows=count, batches=batches, query_ids=tuple(query_ids))

    def insert_dataframe(self, table: str, dataframe: Any) -> InsertReceipt:
        # Object conversion preserves SQL NULL rather than sending NaN/NaT as values.
        import pandas as pd

        frame = dataframe.astype(object).where(pd.notna(dataframe), None)
        return self.insert_rows(
            table, frame.itertuples(index=False, name=None), column_names=list(frame.columns)
        )

    def insert_numpy(self, table: str, array: Any, *, column_names: Sequence[str]) -> InsertReceipt:
        if array.ndim != 2:
            raise ValueError("NumPy input must be two-dimensional")
        return self.insert_rows(table, array.tolist(), column_names=column_names)

    def insert_arrow(self, table: str, arrow: Any) -> InsertReceipt:
        return self.insert_rows(
            table,
            ([row[name] for name in arrow.column_names] for row in arrow.to_pylist()),
            column_names=arrow.column_names,
        )

    def _scope(self, tenant_id: str) -> None:
        if tenant_id != self.config.tenant_id:
            raise TenantError("tenant does not match client scope")

    def _vector(self, vector: list[float]) -> None:
        if len(vector) != self.config.dimensions:
            raise ValueError("embedding dimension mismatch")
        if not all(math.isfinite(x) for x in vector) or not any(vector):
            raise ValueError("embedding must be finite and nonzero")

    def insert_documents(self, documents: list[Document]) -> InsertReceipt:
        for doc in documents:
            self._scope(doc.tenant_id)
            self._vector(doc.embedding)
            if doc.model_version != self.config.model_version:
                raise ValueError("embedding model version mismatch")
        columns = list(Document.model_fields)
        return self.insert_rows(
            "documents",
            ([getattr(doc, name) for name in columns] for doc in documents),
            column_names=columns,
        )

    def search_vectors(
        self, embedding: list[float], *, k: int = 5, metadata: dict[str, str] | None = None
    ) -> list[SearchHit]:
        self._vector(embedding)
        if not 1 <= k <= 100:
            raise ValueError("k must be between 1 and 100")
        params: dict[str, Any] = {
            "tenant": self.config.tenant_id,
            "model": self.config.model_version,
            "vector": embedding,
            "k": k,
        }
        filters = []
        for index, (key, value) in enumerate((metadata or {}).items()):
            params[f"key{index}"], params[f"value{index}"] = key, value
            filters.append(f"AND metadata[{{key{index}:String}}] = {{value{index}:String}}")
        # Only generated placeholder names enter SQL; every filter value is bound.
        sql = f"""SELECT *, 1 - cosineDistance(embedding, {{vector:Array(Float32)}}) AS score
        FROM documents FINAL WHERE tenant_id = {{tenant:String}}
        AND model_version = {{model:String}} {" ".join(filters)}
        ORDER BY score DESC, document_id, chunk_id LIMIT {{k:UInt32}}"""  # noqa: S608 -- placeholders only; values bound
        return [
            SearchHit(
                document=Document.model_validate(
                    {key: value for key, value in row.items() if key != "score"}
                ),
                score=row["score"],
            )
            for row in self.query(sql, params).dictionaries()
        ]

    def delete_documents(self, document_ids: list[str]) -> None:
        if document_ids:
            self.command(
                "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "
                "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "
                "SETTINGS mutations_sync=1",
                {
                    "tenant": self.config.tenant_id,
                    "model": self.config.model_version,
                    "ids": document_ids,
                },
            )

    def insert_features(self, events: list[FeatureEvent]) -> InsertReceipt:
        for event in events:
            self._scope(event.tenant_id)
        columns = list(FeatureEvent.model_fields)
        return self.insert_rows(
            "feature_events",
            ([getattr(event, name) for name in columns] for event in events),
            column_names=columns,
        )

    def get_features_as_of(
        self,
        entity_id: str,
        names: list[str],
        *,
        at: datetime,
        available_at: datetime | None = None,
        max_age_seconds: float | None = None,
    ) -> list[FeatureValue]:
        cutoff = available_at or at
        if at.tzinfo is None or cutoff.tzinfo is None:
            raise ValueError("cutoffs require timezones")
        if max_age_seconds is not None and max_age_seconds < 0:
            raise ValueError("max_age_seconds cannot be negative")
        sql = """SELECT feature_name, value, event_time, available_at FROM feature_events FINAL
        WHERE tenant_id = {tenant:String} AND entity_id = {entity:String}
        AND feature_name IN {names:Array(String)} AND event_time <= {at:DateTime64(6, 'UTC')}
        AND available_at <= {available:DateTime64(6, 'UTC')}
        ORDER BY event_time DESC, available_at DESC, version DESC, event_id DESC
        LIMIT 1 BY feature_name"""
        rows = {
            row["feature_name"]: row
            for row in self.query(
                sql,
                {
                    "tenant": self.config.tenant_id,
                    "entity": entity_id,
                    "names": names,
                    "at": at.astimezone(UTC),
                    "available": cutoff.astimezone(UTC),
                },
            ).dictionaries()
        }
        results = []
        for name in names:
            row = rows.get(name)
            stale = bool(
                row
                and max_age_seconds is not None
                and (at - row["event_time"]).total_seconds() > max_age_seconds
            )
            results.append(
                FeatureValue(
                    feature_name=name,
                    value=row["value"] if row else None,
                    event_time=row["event_time"] if row else None,
                    available_at=row["available_at"] if row else None,
                    stale=stale,
                )
            )
        return results
