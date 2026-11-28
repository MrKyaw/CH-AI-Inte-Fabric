# Technology stack and integration boundaries

Exact resolved Python versions are recorded in `uv.lock`; container selections are recorded in `infra/compose.yaml`. The project targets Python 3.12. Read these executable artifacts rather than assuming a version from a narrative guide.

| Component | Purpose | Integration and limits |
|---|---|---|
| Python and uv | Typed application code, isolated environments, reproducible installation/build | One committed lockfile; `uv sync --locked` rejects stale resolution |
| Pydantic | Validate configuration and public records | Reject unknown fields; validate bounds, timestamps, tenant/model identity, and finite vectors |
| ClickHouse | Analytical storage, cosine ranking, feature history | Real database, not an in-memory substitute; parameterized values and validated identifiers |
| `clickhouse-connect` | HTTP transport, conversion and authentication | Composed through documented public APIs; upstream network/session behavior is retained |
| asyncio and threads | Async-facing I/O around blocking transport where used | Bound admission and worker count; thread cancellation does not terminate server work |
| NumPy | Optional `data` extra for numeric input and deterministic numerical checks | Core-only installation/querying works without NumPy or AI frameworks; no GPU required |
| Pandas and Arrow | Optional tabular ingestion | Database schema remains explicit; unsupported object/nested values fail visibly |
| FastEmbed | Optional CPU-local embeddings | Named model and fixed output dimensions; download/cache requirements are explicit |
| LangChain Core | Optional vector-store/retriever contract | Adapter implements pinned public interfaces; no private upstream inheritance |
| LlamaIndex Core | Optional node/vector-store contract | Preserve source identity and metadata while translating query/result records |
| FastAPI and Uvicorn | Typed local HTTP interface and OpenAPI | Server resolves tenant from credential; no arbitrary SQL endpoint |
| HTTPX | Local HTTP integration and optional Ollama communication | Explicit timeouts; local addresses and error states are documented |
| Kafka and Confluent client | Optional streaming/replay demonstration | At-least-once delivery; commit offsets after acknowledged processing |
| n8n | Optional HTTP orchestration workflow | Importable workflow uses typed API endpoints and runtime credentials |
| OpenTelemetry | Spans, metrics, optional exporter | Record operation/status/duration/batch counts; omit credentials, raw SQL and documents |
| Docker Compose | Isolated local services and health checks | Loopback host bindings; optional profiles avoid starting unnecessary components |
| pytest, Ruff and mypy | Behavioral checks, formatting/linting, static types | Evidence complements integration checks; mocks do not validate live services |
| GitHub Actions | Re-run checks from a clean checkout | Pin actions; do not publish releases or deploy production as a side effect |

## Database transport

The SDK reuses upstream parameter binding, connection handling, TLS verification, and native tabular conversion instead of inventing a transport. Driver query APIs accept typed parameters; identifier validation is still necessary because names are not ordinary bound values. See the official [driver API](https://clickhouse.com/docs/integrations/language-clients/python/driver-api) and [additional options](https://clickhouse.com/docs/integrations/language-clients/python/additional-options).

Clients must not silently share stateful sessions across independent concurrent operations. Contract tests check the exact installed driver. Application-level deadlines and bounded retries supplement, rather than replace, server/driver timeouts.

## Local embeddings and RAG

The semantic model is `BAAI/bge-small-en-v1.5` with 384-dimensional vectors. The implementation downloads the ONNX artifact from `qdrant/bge-small-en-v1.5-onnx-q` at immutable revision `aa8f8b060edb00e03bfdd08813a2949946c8ba55`; `MODEL_VERSION` includes that revision. Its identity travels with every document. Mixing dimensions or versions fails before insertion/search; equal dimensionality alone does not make two embedding models compatible. FastEmbed uses local inference after model download, caching under `.runtime/models` by default. See the official [FastEmbed project](https://github.com/qdrant/fastembed), [base model card](https://huggingface.co/BAAI/bge-small-en-v1.5), and [ONNX artifact](https://huggingface.co/qdrant/bge-small-en-v1.5-onnx-q/tree/aa8f8b060edb00e03bfdd08813a2949946c8ba55) for runtime and model provenance.

The baseline answer is assembled from retrieved passages and retains source IDs. An optional Ollama path permits local generation without paid credentials. Generated text remains untrusted and may be unsupported; the prototype does not claim a factuality guarantee.

Quantized ONNX inference is not guaranteed to produce bit-identical floats for the same text embedded with different batch/padding shapes. A development comparison measured a maximum component difference around `5.4e-5` between a four-input batch and singleton embedding. Offline reproducibility checks therefore compare the same input batch with numeric tolerance; retrieval checks assert expected source ranking separately. This small observation is not a general numerical-error bound.

## Telemetry setup

Core instrumentation is inert until the application configures a provider. `configure_telemetry(endpoint)` from `ai_fabric.telemetry` installs optional OTLP/HTTP span and metric exporters, using service name `ai-integration-fabric`; the CLI opts in when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Providers flush/shut down at process exit. Do not repeatedly initialize global providers in one process.

The optional Compose `telemetry` profile exposes the collector at loopback `http://127.0.0.1:14318`, mapping to collector port 4318. The helper appends `/v1/traces` and `/v1/metrics`; supply the base endpoint. The exporter uses bounded HTTP timeouts and the metric reader exports periodically. Collector debug output is an observation aid, not a retained monitoring dashboard or production alerting service.

## Local resource and diagnostics profile

Compose limits the database container to 2 GiB and two CPUs. `infra/database.xml` bounds server/background pools and disables selected internal trace/text/metric logs. `infra/users.xml` sets the development profile to two query threads, one insert thread, and 512 MiB query memory while disabling query/thread/profile logging. SDK queries also use the configurable `max_query_threads` bound, default two. These are local reproducibility/resource choices, not representative production tuning or per-tenant quotas.

Python dependencies are locked, including the upgraded FastEmbed/Pillow combination used to resolve initial development audit findings. Check `uv.lock` and the [verification record](verification.md) for the actual package versions and advisory-scan evidence. A clean scan is time-bound evidence about known advisories, not a security certification.

## AI framework adapters

Both adapters compose the same tenant-bound SDK retrieval functions. They translate framework documents/nodes, embeddings, metadata, scores, and source IDs. Framework metadata filters must be validated and translated explicitly; unsupported filter semantics must not be silently discarded.

The official contracts are LangChain's [VectorStore](https://reference.langchain.com/python/langchain-core/vectorstores/) and LlamaIndex's [vector-store API](https://developers.llamaindex.ai/python/framework-api-reference/storage/vector_store/). Installed signatures and contract tests take precedence over examples for other framework versions.

## Optional service isolation

Kafka, n8n, telemetry exporters, embeddings, and Ollama are optional capabilities with their own prerequisites. Core imports should remain usable without those extras. Requesting an unavailable optional capability must produce an installation/configuration error, not pretend to complete the operation.

## Decisions and exclusions

See [ADR 0001](adr/0001-transport.md) and [ADR 0002](adr/0002-prototype-boundaries.md). The prototype does not implement a new database, wire protocol, guaranteed exactly-once insertion, cloud deployment, Feast, Spark/Flink, dbt, or additional orchestration engines. Those are future extensions with independent evidence requirements.
