# Requirement traceability and acceptance

This matrix traces the complete source blueprint into implementation responsibilities, required scenarios, and explanatory documentation. It specifies what must be checked; execution status belongs only in the [verification report](verification.md). Source identities are in the [blueprint inventory](blueprint-inventory.md).

| ID | Capability and code responsibility | Acceptance evidence | Explanation |
|---|---|---|---|
| R01 | `FabricClient` and `AsyncFabricClient`; validated config/results; driver lifecycle | Real bound-parameter query and insertion round trip, aware timestamps, cleanup, repeated close and closed-client failures | [API](api.md), [architecture](architecture.md) |
| R02 | Row batching and async admission/worker bounds | Measured batch sizes and active/pending work; saturation, cancellation, concurrent requests and shutdown | [API](api.md), [testing](testing.md) |
| R03 | Pandas, NumPy and Arrow insertion | Real null, aware timestamp, number and array round trips; explicit unsupported input failures | [API conversions](api.md#conversions-and-unsupported-inputs) |
| R04 | Tenant/model-scoped cosine search and metadata predicates; optional ANN experiment | Exact seeded ranking and filtering, tenant/model exclusions, measured ANN recall when supported | [Architecture](architecture.md#retrieval-and-cited-answers), [benchmarks](benchmarks.md) |
| R05 | Optional LangChain and LlamaIndex adapters | Pinned public interface contracts plus real insertion/retrieval and retained source IDs | [Technology](technology.md#ai-framework-adapters) |
| R06 | Local embedding and cited RAG workflows | Downloaded-model execution, reproducible retrieval evaluation, correct returned sources, no silent remote fallback | [User guide](user-guide.md#4-run-local-semantic-retrieval-and-cited-answers) |
| R07 | Validated names/values, verified TLS, redaction, bounded reads, ambiguous writes and tenant scope | Injection, secret redaction, connection/timeout faults, unavailable server, interrupted write, least privilege and row-policy denial | [Security](security.md), [API failures](api.md#error-and-retry-semantics) |
| R08 | uv packaging, typed examples, CLI/API, docs and CI | Clean installation, executable examples, lint/type/test/build checks, local links and source-walkthrough consistency | [Testing](testing.md), [local source walkthrough instructions](testing.md#local-source-walkthrough) |
| R09 | Tenant-scoped event/availability cutoffs and freshness/missing values | Future event and late-availability leakage exclusion; version/tie behavior, stale and missing results | [Architecture](architecture.md#historical-features-and-leakage-prevention), [user guide](user-guide.md#5-retrieve-features-without-future-leakage) |
| R10 | Kafka replay consumer/producer, n8n HTTP workflow and bounded scheduler | Live broker replay with stable IDs and offset behavior, real imported/executed HTTP workflow, finite scheduler iterations and shutdown | [User guide](user-guide.md#7-exercise-optional-integrations), [operations](operations.md) |
| R11 | Operation spans and duration/failure/batch metrics | Capture success/failure/batch telemetry, verify no credentials/SQL/document text, exercise exporter when configured | [Technology](technology.md), [security](security.md) |

## Document-level disposition

| Blueprint document | Implemented interpretation |
|---|---|
| `README.md` | Neutral product name; accurate installation and status links; explicit vendor dependency |
| `prd.md` | All R01–R11 included by user choice; quality targets become explicit gates/evidence |
| `architecture.md` | Domain contracts, composition, scoped data, local deployment, reliability and flow diagrams |
| `roadmap.md` | Delivery ordered by dependencies; optional later roadmap work remains future work |
| `docs/repository-layout.md` | `src/ai_fabric`, tests, examples, infrastructure, CI and documentation; neutral module names |
| `docs/api.md` | Concrete typed SDK/CLI/HTTP contracts and failure semantics |
| `docs/testing.md` | Unit, contract, real integration, faults, security, build/install and CI checks |
| `docs/benchmarks.md` | Direct-client baseline with declared workload, raw results, latency/throughput/memory and recall |
| `docs/security.md` | Threat model, least privilege, redaction, TLS, limits, tenant controls and residual risks |
| `docs/adr/0001-upstream-client.md` | [ADR 0001](adr/0001-transport.md) adopts driver composition |
| `skills.md` | Engineering competencies realized through typed code, isolated adapters, verified contracts and documentation |
| `AGENTS.md` | Kept as source evidence; repository guidance is independently scoped to authorized work |
| `CONTRIBUTING.md` | Reproducible changes, tests, documentation, secret protection and honest evidence |

## Completion rules

Every mandatory scenario needs an executed result. Mocks prove local behavior only. Imported workflow JSON does not establish n8n execution; a producer/consumer import does not establish broker replay; deterministic test vectors do not establish semantic-model quality. Failed or unavailable checks remain visible and prevent describing their capability as verified.

Core branch coverage must be at least 85%, without excluding difficult code merely to meet the number. Optional ANN recall target is 0.90 at k=10 on a declared dataset when supported, and is distinct from exact-search correctness. No benchmark threshold is a claim until its workload and measurements are recorded.
