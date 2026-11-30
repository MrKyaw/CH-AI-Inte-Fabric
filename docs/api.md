# API, configuration, and data contracts

The executable definitions in `src/ai_fabric` and the installed OpenAPI schema are authoritative. The [locally generated source walkthrough](testing.md#local-source-walkthrough) explains each line. This is a prototype API: consumers should pin the distribution version and review changes before upgrading.

## Configuration

Construct `FabricConfig` directly or call `FabricConfig.from_env()`. Environment keys use the `FABRIC_` prefix followed by the upper-case field name. Unknown constructor fields are rejected. Secret values use a redacted representation; redaction is not permission to log the complete environment.

| Field | Default | Meaning |
|---|---|---|
| `host`, `port` | `127.0.0.1`, `18123` | Loopback database HTTP endpoint |
| `database` | `fabric` | Validated database identifier |
| `username`, `password` | Local development defaults | Runtime database credentials; provide secrets only at runtime |
| `tenant_id` | `demo` | Domain operations are scoped to this tenant |
| `secure` | `false` | Remote connections require verified TLS |
| `connect_timeout`, `timeout` | 5, 15 seconds | Connection and operation limits, within validated bounds |
| `read_retries` | 2 | Additional transient-read attempts; never automatic write replay |
| `batch_size` | 1000 | Maximum rows handed to one row-insert batch |
| `max_query_threads` | 2 | Per-query database execution thread limit; validated range 1–16 |
| `max_concurrency` | 4 | Active async work bound and per-application authenticated HTTP database-operation bound |
| `queue_capacity` | 16 | Pending async-work bound; HTTP overload fails immediately instead of queuing |
| `dimensions` | 384 | Required vector length |
| `model_version` | Pinned `BAAI/bge-small-en-v1.5` artifact revision | Exact model identity required for documents and searches; see `src/ai_fabric/embeddings.py` |

Do not point local initialization commands at a shared database. `initialize_schema()` is an explicit administrative action. A runtime client should use a role that cannot create schemas or change policies.

## Synchronous SDK

```python
from ai_fabric import FabricClient, FabricConfig

with FabricClient(FabricConfig.from_env()) as client:
    result = client.query("SELECT {value:UInt32} AS value", {"value": 42})
    assert result.dictionaries() == [{"value": 42}]
```

| Operation | Contract |
|---|---|
| `query(sql, parameters=None)` | Return `QueryResult(columns, rows, query_id)`; intended for trusted read SQL |
| `command(sql, parameters=None)` | Explicit administrative command; never transparently replay |
| `initialize_schema()` | Create the configured database and document/feature tables if absent |
| `insert_rows(table, rows, *, column_names)` | Consume an iterable in bounded batches and return `InsertReceipt` |
| `insert_dataframe(table, dataframe)` | Convert tabular nulls to SQL nulls, then insert against an explicit schema |
| `insert_numpy(table, array, *, column_names)` | Require a two-dimensional array and explicit column names |
| `insert_arrow(table, arrow)` | Convert Arrow records against their explicit column names |
| `insert_documents(documents)` | Validate tenant, dimensions and model identity before insertion |
| `search_vectors(embedding, *, k=5, metadata=None)` | Return tenant/model-scoped exact cosine `SearchHit` records; `k` is 1–100 |
| `delete_documents(document_ids)` | Explicit scoped deletion for framework lifecycle behavior; not exposed as arbitrary HTTP SQL |
| `insert_features(events)` | Validate tenant and insert historical feature events |
| `get_features_as_of(entity_id, names, *, at, available_at=None, max_age_seconds=None)` | Return eligible historical values, including missing/stale states |
| `close()` | Close an owned transport; repeated close is safe |

Database/table/column identifiers are validated; data values use parameter binding. The SQL SDK is a trusted developer surface, not an authorization sandbox. A string-prefix read guard cannot establish that arbitrary user SQL is safe.

`insert_rows` bounds the batch sent to the driver. The caller's DataFrame/NumPy/Arrow object already occupies memory, and conversion can allocate additional memory. Do not interpret batching as a bound on the caller's entire dataset.

## Async ownership

Use `AsyncFabricClient` as an async context manager. The async facade bounds admitted and active work and owns the underlying synchronous resources. Its public operations mirror supported synchronous methods.

```python
from ai_fabric import AsyncFabricClient, FabricConfig


async def example() -> None:
    async with AsyncFabricClient(FabricConfig.from_env()) as client:
        result = await client.query("SELECT 1 AS value")
        assert result.rows == ((1,),)
```

A cancelled await does not prove that the worker thread or server query stopped. Retain the operation identifier for diagnosis and wait for owned work to complete during shutdown. Saturation must be observable; callers should reduce submissions or implement bounded backpressure, not spin in unbounded retries.

Async startup also owns its constructor work. If entering the context fails or is cancelled while the transport is being initialized, the facade waits for that initialization result, closes any resulting client, and shuts down the executor before propagating the original failure/cancellation. Entering an already closed async facade fails explicitly.

## Public records

| Record | Fields and semantics |
|---|---|
| `Document` | `tenant_id`, `document_id`, `chunk_id`, `text`, `embedding`, `model_version`, `metadata`, `version`, `ingested_at` |
| `QueryResult` | Ordered column names, immutable outer row tuples, operation identifier; `dictionaries()` converts rows by column name |
| `InsertReceipt` | Acknowledged row count, batch count, and operation identifiers |
| `SearchHit` | Validated `document` plus cosine similarity `score`; larger is closer |
| `FeatureEvent` | Tenant/entity/feature identity, aware `event_time` and `available_at`, finite numeric `value`, `version`, stable `event_id` |
| `FeatureValue` | Feature name, optional value/timestamps, and `stale`; absence is not zero |
| `RagAnswer` | `answer`, retained source hits, and response `mode` |

Timestamps require timezones and are normalized to UTC. Embeddings must be finite, nonzero, within declared dimensions, and from the declared model. Document metadata is a string-to-string map; nested metadata and arbitrary filter expressions are outside this contract.

Replaying documents with the same logical ID/version is not a uniqueness transaction. Producers must use a consistent version policy. Feature IDs should be assigned by the producer and retained across retries; generating a fresh ID during replay creates a distinct event.

## Error and retry semantics

Invalid input fails before network work where validation is possible. Structured SDK failures distinguish a closed client, tenant mismatch, read failure, saturation, and uncertain write outcome. Exceptions omit raw server text that may contain SQL or secret values.

Transient reads receive bounded backoff within the retry budget. Server rejection is not a transient read. A write/command failure after transmission may mean the server committed the operation but the acknowledgement was lost; `AmbiguousWriteError` requires reconciliation. Earlier acknowledged batches remain written even if a later batch fails. The facade does not replay writes, but upstream connection-reset recovery can retry an underlying request once; this is not an exactly-once transport guarantee.

Driver socket timeouts and server execution limits are separate from a strict caller wall-clock deadline. Verify end-to-end timing under the actual transport and workload; do not assume a Python cancellation rolls back a transmitted write.

## HTTP API

Start the local server using the documented CLI `serve` command. `/docs` provides interactive OpenAPI documentation; `/openapi.json` is the machine-readable schema. Use a runtime bearer credential configured in `FABRIC_API_TOKENS`, a JSON object mapping credentials to tenant IDs. Do not commit or echo real credentials.

| Endpoint | Purpose |
|---|---|
| `GET /health` | Process health |
| `GET /ready` | Database readiness |
| `POST /documents` | Validate and insert scoped documents |
| `POST /search` | Vector search with bounded `k` and supported metadata filters |
| `POST /rag` | Return cited extracts from supplied query vectors; local generation is a separate SDK capability |
| `POST /features` | Insert scoped historical feature events |
| `POST /features/as-of` | Retrieve historical feature values using explicit cutoffs |

The server derives tenant identity from the credential mapping, rather than trusting a caller-supplied tenant selection. Domain records from a different tenant are rejected. HTTP callers never receive a general SQL endpoint. Authentication failures, validation errors, dependency unavailability, saturation, and upstream failures remain distinguishable in the API's response status/schema.

Current request envelopes are `{"documents": [...]}`, `{"embedding": [...], "k": 5, "metadata": {}}`, `{"events": [...]}`, and `{"entity_id": "...", "names": [...], "at": "...", "available_at": "...", "max_age_seconds": 3600}`. `/rag` uses the same request schema as `/search`. Documents/events are limited to 1–1000 records per HTTP request. Bearer credential keys must have at least 16 characters. `/health` is unauthenticated; `/ready` requires a valid credential. Domain validation returns 422, a missing/unknown credential returns 401, tenant mismatch returns 403, oversized request bodies return 413, and SDK availability/overload failures return 503.

The ASGI body boundary counts actual bytes before JSON parsing and rejects more than 4 MiB, including chunked requests. This is a per-request limit, not an aggregate connection/memory budget. Authenticated database operations acquire a nonblocking `BoundedSemaphore(max_concurrency)` for each application instance, including client construction and cleanup. Capacity is released even when initialization or processing fails. There is no HTTP pending-work queue: an exhausted application returns 503 immediately. Multiple application processes each own their own bound; deployment-wide rate/connection limits require an external server policy.

The Compose `app`/`workflows` API service intentionally uses three-dimensional synthetic vectors, model identity `test`, tenant `demo`, and a clearly published local fixture credential. This differs from the host CLI's default real embedding configuration. Replace the fixture identity/credential and review transport/access controls before any exposure beyond local demonstrations.

The CLI has `init`, `ingest FILE`, `search --vector JSON --k N`, `rag --vector JSON --k N`, `features-load FILE`, `features-as-of --entity ID --at ISO_TIMESTAMP --names NAME ...`, and `serve --host ADDRESS --port PORT`. `serve` defaults to loopback port 18080 and configures Uvicorn's connection/task concurrency limit to `max_concurrency + queue_capacity` (20 by default), in addition to the app's database-operation admission bound. That server limit can reject requests before domain processing, including health probes under overload. CLI ingestion files are JSON arrays, whereas HTTP insertion uses the named envelope above. The CLI's RAG command returns extracts from an explicit vector; text embedding and optional local generation are demonstrated through Python examples.

## Conversions and unsupported inputs

Use explicit database column types and ordered columns. Tests cover the supported null, timestamp, numeric, and array cases. Mixed arbitrary Python objects, ambiguous timezone-naive timestamps, ragged arrays, and schema-incompatible values are unsupported and must fail visibly. Conversion support does not promise automatic schema inference or lossless handling of every third-party extension dtype.
