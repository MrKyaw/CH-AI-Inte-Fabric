# Graph Report - AI Integration Fabric  (2026-11-28)

## Corpus Check
- Corpus is ~28,309 words - fits in a single context window. You may not need a graph.

## Summary
- 628 nodes · 1366 edges · 31 communities (28 shown, 3 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 156 edges (avg confidence: 0.91)
- Token cost: host semantic usage unavailable; counters are placeholders

## Community Hubs (Navigation)
- Core Connections
- Errors Connections
- Core Connections
- Api Connections
- Adapters Connections
- Streaming Connections
- Knowledge Graph Connections
- Adapters Connections
- Documentation Connections
- Ci Connections
- Http Limits Connections
- Otel Connections
- Api Connections
- Compose Connections
- Architecture Connections
- Compose Connections
- Compose Connections
- Testing Connections
- Requirements Connections
- Technology Connections
- Compose Connections
- Compose Connections
- Compose Connections
- Api Connections
- Compose Connections
- Compose Connections
- Compose Connections
- Knowledge-Graph Connections
- Run-Workflow Connections
- Pyproject Connections

## God Nodes (most connected - your core abstractions)
1. `FabricClient` - 89 edges
2. `Document` - 36 edges
3. `create_app()` - 31 edges
4. `FabricConfig` - 28 edges
5. `FabricError` - 28 edges

## Surprising Connections (you probably didn't know these)
- `FabricClient synchronous SDK contract` --references--> `FabricClient`  [EXTRACTED]
  docs/api.md → src/ai_fabric/client.py
- `AsyncFabricClient bounded ownership` --references--> `AsyncFabricClient`  [EXTRACTED]
  docs/api.md → src/ai_fabric/concurrency.py
- `Validated FabricConfig contract` --references--> `FabricConfig`  [EXTRACTED]
  docs/api.md → src/ai_fabric/config.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Historical feature eligibility** — docs_requirements_r09, docs_architecture_historical_cutoffs, docs_api_public_records [EXTRACTED 1.00]
- **Authenticated tenant boundary** — docs_api_http_api, docs_api_public_records, docs_security_tenant_authorization, agents_tenant_scope [EXTRACTED 1.00]
- **Reviewable graph navigation and refresh** — agents_graph_first_navigation, docs_knowledge_graph_freshness, docs_knowledge_graph_manual_refresh, docs_knowledge_graph_semantic_provenance [EXTRACTED 1.00]
- **Evidence-bounded verification** — docs_testing_acceptance_gates, docs_testing_live_evidence, docs_verification_local_acceptance, docs_verification_linux_ci [EXTRACTED 1.00]

## Communities (31 total, 3 thin omitted)

### Community 0 - "Core Connections"
Cohesion: 0.05
Nodes (28): FabricClient, AsyncFabricClient, FabricConfig, identifier(), ClosedError, statements(), InsertReceipt, QueryResult (+20 more)

### Community 1 - "Errors Connections"
Cohesion: 0.07
Nodes (17): DocumentBatch, FeatureBatch, FeatureRequest, SearchRequest, AmbiguousWriteError, FabricError, QueryError, QueueFullError (+9 more)

### Community 2 - "Core Connections"
Cohesion: 0.07
Nodes (21): client(), config(), pytest_collection_modifyitems(), test_invalid_inputs_and_computation_failure_are_bounded(), test_offline_missing_model_is_actionable(), make_document(), test_async_real_round_trip_and_concurrent_reads(), test_database_denies_unprivileged_write_and_cross_tenant_reads() (+13 more)

### Community 3 - "Api Connections"
Cohesion: 0.06
Nodes (13): create_app(), rag(), scoped_client(), flush(), configure_telemetry(), operation(), test_http_ingest_search_rag_features_and_authorization(), test_api_rejects_invalid_credential_configuration() (+5 more)

### Community 4 - "Adapters Connections"
Cohesion: 0.08
Nodes (7): FabricVectorStore, FabricVectorStore, test_langchain_rejects_unsupported_controls(), test_langchain_roundtrip_retriever_and_delete(), test_llama_rejects_unimplemented_search_options(), test_llama_roundtrip_filters_and_reference_delete(), TestEmbeddings

### Community 5 - "Streaming Connections"
Cohesion: 0.09
Nodes (11): main(), publish_documents(), replay_documents(), Document, document(), test_consumer_commits_only_after_database_ack_and_closes(), uncertain_write(), test_invalid_broker_records_never_commit() (+3 more)

### Community 6 - "Knowledge Graph Connections"
Cohesion: 0.13
Nodes (10): main(), main(), main(), test_real_read_timeout_is_bounded_and_redacted(), build(), check(), digest(), main() (+2 more)

### Community 7 - "Adapters Connections"
Cohesion: 0.11
Nodes (10): LocalLangChainEmbeddings, main(), main(), main(), main(), LocalEmbedder, ExtractiveRag, test_extracts_preserve_sources_and_empty_state() (+2 more)

### Community 8 - "Documentation Connections"
Cohesion: 0.12
Nodes (10): check_links(), digest(), expected(), explain_config(), explain_python(), expression(), main(), python_context() (+2 more)

### Community 9 - "Ci Connections"
Cohesion: 0.09
Nodes (21): FABRIC_INTEGRATION, UV_CACHE_DIR, jobs, prototype, name, on, pull_request, push (+13 more)

### Community 10 - "Http Limits Connections"
Cohesion: 0.12
Nodes (5): RequestSizeLimit, test_chunked_oversize_is_rejected_before_downstream_app(), test_disconnect_during_body_does_not_call_application(), test_non_http_scope_is_passed_through_unchanged(), test_small_exact_limit_and_empty_body_forward_once()

### Community 11 - "Otel Connections"
Cohesion: 0.12
Nodes (16): verbosity, exporters, debug, endpoint, exporters, receivers, protocols, metrics (+8 more)

### Community 12 - "Api Connections"
Cohesion: 0.17
Nodes (13): Validated FabricConfig contract, FabricClient synchronous SDK contract, Explicit-schema tabular conversions, SDK-centered dependency direction, Complete blueprint source traceability, Isolated local service lifecycle, R01 Typed sync and async query/insert, R02 Batching and concurrency bounds (+5 more)

### Community 13 - "Compose Connections"
Cohesion: 0.14
Nodes (14): KAFKA_ADVERTISED_LISTENERS, KAFKA_CONTROLLER_LISTENER_NAMES, KAFKA_CONTROLLER_QUORUM_VOTERS, KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS, KAFKA_HEAP_OPTS, KAFKA_INTER_BROKER_LISTENER_NAME, KAFKA_LISTENER_SECURITY_PROTOCOL_MAP, KAFKA_LISTENERS (+6 more)

### Community 14 - "Architecture Connections"
Cohesion: 0.25
Nodes (7): Versioned tenant and model document identity, Exact cosine retrieval and retained sources, Filtered ANN recall against exact results, R04 Scoped vector retrieval, R06 Local embeddings and cited RAG, Pinned CPU-local embedding artifacts, Bounded retrieval and ANN experiment evidence

### Community 15 - "Compose Connections"
Cohesion: 0.20
Nodes (10): build, depends_on, mem_limit, ports, profiles, context, dockerfile, condition (+2 more)

### Community 16 - "Compose Connections"
Cohesion: 0.20
Nodes (10): condition, api, command, depends_on, entrypoint, image, mem_limit, profiles (+2 more)

### Community 17 - "Testing Connections"
Cohesion: 0.25
Nodes (9): Python 3.12 and uv toolchain, Prototype 0.1.0 delivery, Reproducible contributions, Comparable direct-client benchmark protocol, R08 Reproducible developer experience, Layered acceptance and quality gates, Source-hashed line-by-line walkthrough, Successful independent Linux verification (+1 more)

### Community 18 - "Requirements Connections"
Cohesion: 0.22
Nodes (5): Validated public records and identities, R09 Historical feature retrieval, R10 Streaming and orchestration, Finite historical-feature scheduler, Headless n8n ingest-search-extract workflow

### Community 19 - "Technology Connections"
Cohesion: 0.25
Nodes (5): Local vendor-neutral prototype boundaries, Bounded payload-free diagnostics, R11 Payload-free telemetry, Opt-in OTLP spans and metrics, Private vulnerability reporting

### Community 20 - "Compose Connections"
Cohesion: 0.25
Nodes (7): image, mem_limit, ports, profiles, name, services, kafka

### Community 21 - "Compose Connections"
Cohesion: 0.25
Nodes (8): cpus, environment, image, mem_limit, ports, volumes, CLICKHOUSE_SKIP_USER_SETUP, database

### Community 22 - "Compose Connections"
Cohesion: 0.25
Nodes (8): FABRIC_DEMO_TOKEN, N8N_BLOCK_ENV_ACCESS_IN_NODE, N8N_COMMUNITY_PACKAGES_ENABLED, N8N_DIAGNOSTICS_ENABLED, N8N_LOG_LEVEL, N8N_VERSION_NOTIFICATIONS_ENABLED, NODES_INCLUDE, environment

### Community 23 - "Api Connections"
Cohesion: 0.29
Nodes (5): Tenant-bound domain HTTP API, R07 Reliability and tenant security, Server-controlled tenant authorization, AI Integration Fabric, Public bug feature and question channels

### Community 24 - "Compose Connections"
Cohesion: 0.29
Nodes (7): environment, FABRIC_API_TOKENS, FABRIC_DIMENSIONS, FABRIC_HOST, FABRIC_MODEL_VERSION, FABRIC_PORT, OTEL_EXPORTER_OTLP_ENDPOINT

### Community 25 - "Compose Connections"
Cohesion: 0.57
Nodes (7): healthcheck, healthcheck, interval, retries, test, timeout, healthcheck

### Community 26 - "Compose Connections"
Cohesion: 0.29
Nodes (7): command, image, mem_limit, ports, profiles, volumes, collector

### Community 27 - "Knowledge-Graph Connections"
Cohesion: 0.53
Nodes (4): Portable source and artifact freshness checks, Pinned isolated Graphify environment, Manual code and document refresh workflow, Repository knowledge graph navigation artifacts

## Knowledge Gaps
- **12 isolated node(s):** `ai-integration-fabric`, `Prototype 0.1.0 delivery`, `Comparable direct-client benchmark protocol`, `Bounded payload-free diagnostics`, `R02 Batching and concurrency bounds` (+7 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 245 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FabricClient` connect `Core Connections` to `Errors Connections`, `Core Connections`, `Api Connections`, `Adapters Connections`, `Streaming Connections`, `Knowledge Graph Connections`, `Adapters Connections`, `Api Connections`?**
  _High betweenness centrality (0.322) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `FabricClient` (e.g. with `main()` and `main()`) actually correct?**
  _`FabricClient` has 23 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ai-integration-fabric`, `Prototype 0.1.0 delivery`, `Comparable direct-client benchmark protocol` to the rest of the system?**
  _12 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Core Connections` be split into smaller, more focused modules?**
  _Cohesion score 0.051791629027401385 - nodes in this community are weakly interconnected._
- **Why does `services` connect `Compose Connections` to `Streaming Connections`, `Compose Connections`, `Compose Connections`, `Compose Connections`, `Compose Connections`?**
  _High betweenness centrality (0.209) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `Document` (e.g. with `main()` and `main()`) actually correct?**
  _`Document` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `Errors Connections` be split into smaller, more focused modules?**
  _Cohesion score 0.06572769953051644 - nodes in this community are weakly interconnected._
## Integrity notes

The normalized graph has no dangling endpoints. Raw extraction reports 252 unresolved references and 55 potential parallel-edge collapses in the undirected navigation graph. `extraction.json` preserves the original records; `diagnostics.json` records counts. This index is not a complete runtime call graph.

## Extraction accounting

Semantic extraction was performed by the assistant. Host-agent token counts are unavailable; zero counters mean unreported usage, not zero token consumption. No external model API was called.
