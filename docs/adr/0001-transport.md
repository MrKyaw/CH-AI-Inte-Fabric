# ADR 0001: Compose the public upstream transport

Status: accepted for the prototype.

## Context

The project needs typed analytical ingestion/retrieval and predictable failures. Reimplementing authentication, protocol details, conversions, pooling, and TLS would add substantial maintenance work without evidence of a capability gap.

## Decision

Compose `clickhouse-connect` through its public APIs. Configure verified TLS for remote connections, disable stateful session auto-generation for independent concurrent work, set explicit timeouts, and disable configured status-query retries. Validate configuration and identifiers before crossing the boundary; bind values using the driver.

The facade owns lifecycle and exposes sanitized typed results/errors. Optional AI adapters compose the domain client rather than inheriting private driver internals.

## Consequences and alternatives

A custom HTTP client or another native transport could provide different cancellation/retry behavior, but would need independent protocol/security/conversion evidence. No measured limitation currently justifies that maintenance burden.

The facade itself does not replay writes. The pinned upstream driver's connection-reset recovery may retry an underlying request once, even when configured query retries are zero. Therefore stable logical identity, version discipline, reconciliation, and explicit ambiguous outcomes remain necessary. This transport choice does not offer exactly-once delivery or a transactional rollback for interrupted insertion.

Thread/async cancellation may stop a caller from waiting without stopping server work. Revisit this decision if verified upstream limitations prevent the documented failure or concurrency contracts, and compare alternatives using a reproducible workload before changing transports.

Official references: [driver API](https://clickhouse.com/docs/integrations/language-clients/python/driver-api), [additional options](https://clickhouse.com/docs/integrations/language-clients/python/additional-options), and the pinned driver's installed implementation used during verification.
