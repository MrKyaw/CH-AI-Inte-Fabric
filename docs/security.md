# Security and threat model

This is a local engineering prototype using synthetic data. It is not a compliance certification or a production security assessment. The SDK is a trusted developer API; the HTTP layer exposes constrained domain operations.

## Assets and trust boundaries

Protect runtime credentials, tenant records, document text/vectors, feature history, model identity, query results, and operational metadata. Treat HTTP payloads, streamed messages, imported workflow input, retrieved documents, and model output as untrusted data.

Credentials cross from the runtime environment into driver/API initialization. Tenant identity crosses from authenticated HTTP credentials into a tenant-bound domain client. SQL values cross through driver binding. Optional model services receive retrieved context locally only when generation is explicitly requested.

| Threat | Controls | Residual risk / verification |
|---|---|---|
| SQL injection | Bound values; validated identifier syntax; no arbitrary SQL HTTP endpoint | Trusted raw SQL SDK can execute privileged operations; it is not a query sandbox |
| Tenant crossover | Server-controlled credential-to-tenant mapping, domain tenant validation, scoped reads and database row policies | Application checks alone do not constrain an administrator credential; test runtime role/row-policy behavior |
| Credential/payload exposure | SecretStr representations, sanitized errors, payload-free telemetry | Do not dump environment, upstream exceptions, SQL, prompts, or local runtime evidence into published logs |
| Resource exhaustion | Bounded batch size, `k`, vectors, async admission/workers, HTTP 4 MiB body boundary and per-app operation semaphore | Input/conversion objects occupy memory; per-request/per-process bounds do not replace aggregate connection/rate policy |
| Unsafe retry | Facade does not replay writes; ambiguous outcomes are explicit | Upstream reconnect logic may itself retry a reset request; no exactly-once claim |
| Untrusted model/retrieved content | Retrieval remains data; no automatic SQL/shell/tool execution; explicit citations | Generated answers can be wrong or unsupported; evaluate quality and do not use for consequential decisions |
| Streaming replay | Stable event IDs, versions, commit offsets after success, read-time duplicate resolution | Insert and offset commit are not one transaction; physical duplicates and ambiguous outcomes remain possible |
| Supply-chain compromise | Locked dependencies, pinned services/actions, dependency/license review and scanning | A clean advisory scan cannot establish absence of unknown vulnerabilities |
| Network interception | Verified TLS for remote database connections | Default development HTTP is loopback-only; containers and host gateway behavior require deliberate configuration |
| Workflow misuse | Typed authenticated HTTP operations; runtime credentials | Imported n8n workflow does not authorize arbitrary external actions; limit credentials and endpoints |

## Runtime credentials and least privilege

Use separate setup/admin and runtime database credentials. Initialize only the isolated local schema. Runtime roles should have only required read/insert privileges and an appropriate tenant row policy; they should not create databases, alter security policy, or inspect other tenants. Store real passwords/tokens only in the runtime secret environment. Published fixtures use synthetic values only.

The API maps bearer credentials to tenant IDs on the server. Caller fields cannot grant access to another tenant. Reusing one privileged database credential for many tenants increases the impact of an application bug; the stronger boundary is a tenant-restricted database principal.

## Reliability is part of security

The facade disables configured driver query-status retries and never explicitly replays an insertion. However, the pinned driver's connection-reset recovery can retry an underlying request once. A reset after server acceptance can therefore produce a replay before the facade sees a result. This inherited behavior is documented, not described as an exactly-once transport guarantee.

Use stable logical identity/version policies and reconcile ambiguous writes. Do not retry by generating a new feature event ID. Do not assume background merging enforces uniqueness, performs a rollback, or validates producer version discipline.

## HTTP and model exposure

Keep the API on loopback for local use. Public exposure requires a reviewed reverse proxy, TLS, request-size/rate limits, credential lifecycle, audit retention, and monitoring; those deployment controls are outside this prototype. Interactive API documentation may be useful locally but needs deliberate access policy when hosted.

The application already enforces a 4 MiB body limit for known-length/chunked input before JSON parsing and returns 413 for oversized bodies. Per-app nonblocking admission returns 503 at `max_concurrency` active authenticated database operations, releasing capacity during failure cleanup. These controls do not bound total open connections, all request buffering across processes, or an external reverse proxy's behavior.

Compose's API credential is a published synthetic local fixture, not a private credential. It is deliberately unsuitable for a remotely exposed service. The local database configuration also permits setup with the development principal; tenant-policy tests demonstrate configured restrictions but do not transform the default local stack into a hardened multi-user deployment.

Local server query logs, query-thread/profile logs, and selected trace/metric/text logs are disabled to reduce payload exposure and background overhead. Application spans/metrics remain payload-free. Disabling database diagnostic logs reduces incident evidence; any future deployment must review log data minimization, retention, and access instead of enabling payload-bearing diagnostics indiscriminately.

The optional Ollama endpoint receives the question and retrieved context. Keep it local and avoid sensitive datasets. Source documents and model output cannot modify system policy or grant new capabilities. No remote provider fallback is permitted without explicit configuration and authorization.

## Reporting and remaining work

See [SECURITY.md](../SECURITY.md). Validate the controls with [security/failure scenarios](testing.md) and consult [verification](verification.md) for actual evidence. Before any production use, obtain independent review of authentication, tenant policies, supply chain, network boundaries, workload limits, backups, retention, and incident ownership.
