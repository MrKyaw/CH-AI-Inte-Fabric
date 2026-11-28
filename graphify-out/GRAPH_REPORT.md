# Graph Report - AI Integration Fabric  (2026-11-28)

## Corpus Check
- Corpus is ~28,985 words - fits in a single context window. You may not need a graph.

## Summary
- 637 nodes · 1396 edges · 34 communities (29 shown, 5 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 156 edges (avg confidence: 0.91)
- Token cost: host semantic usage unavailable; counters are placeholders

## Community Hubs (Navigation)
- Types Connections
- Client Connections
- Api Connections
- Knowledge Graph Connections
- Core Connections
- Adapters Connections
- Documentation Connections
- Langchain Connections
- Http Limits Connections
- Ci Connections
- Streaming Connections
- Adapters Connections
- Compose Connections
- Otel Connections
- Concurrency Connections
- Compose Connections
- Architecture Connections
- Compose Connections
- Knowledge-Graph Connections
- Testing Connections
- Api Connections
- Architecture Connections
- Technology Connections
- Compose Connections
- Compose Connections
- Api Connections
- Api Connections
- Compose Connections
- Compose Connections
- Compose Connections
- Architecture Connections
- Run-Workflow Connections
- Pyproject Connections

## God Nodes (most connected - your core abstractions)
1. `FabricClient` - 90 edges
2. `Document` - 36 edges
3. `create_app()` - 31 edges
4. `FabricConfig` - 28 edges
5. `FabricError` - 28 edges

## Surprising Connections (you probably didn't know these)
- `FabricClient synchronous SDK contract` --references--> `FabricClient`  [EXTRACTED]
  docs/api.md → src/ai_fabric/client.py
- `Shared FabricClient execution core` --references--> `FabricClient`  [EXTRACTED]
  README.md → src/ai_fabric/client.py
- `AsyncFabricClient bounded ownership` --references--> `AsyncFabricClient`  [EXTRACTED]
  docs/api.md → src/ai_fabric/concurrency.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Historical feature eligibility** — docs_requirements_r09, docs_architecture_historical_cutoffs, docs_api_public_records [EXTRACTED 1.00]
- **Authenticated tenant boundary** — docs_api_http_api, docs_api_public_records, docs_security_tenant_authorization, agents_tenant_scope [EXTRACTED 1.00]
- **Reviewable graph navigation and refresh** — agents_graph_first_navigation, docs_knowledge_graph_freshness, docs_knowledge_graph_manual_refresh, docs_knowledge_graph_semantic_provenance [EXTRACTED 1.00]
- **Evidence-bounded verification** — docs_testing_acceptance_gates, docs_testing_live_evidence, docs_verification_local_acceptance, docs_verification_linux_ci [EXTRACTED 1.00]
- **Supported entry points share the SDK core** — readme_shared_execution_core, docs_api_sync_sdk, docs_api_async_ownership, docs_api_http_api, docs_technology_framework_adapters [EXTRACTED 1.00]

## Communities (34 total, 5 thin omitted)

### Community 0 - "Types Connections"
Cohesion: 0.05
Nodes (22): main(), DocumentBatch, FeatureBatch, FeatureRequest, SearchRequest, ClosedError, FabricError, QueueFullError (+14 more)

### Community 1 - "Client Connections"
Cohesion: 0.06
Nodes (31): main(), FabricClient, FabricConfig, identifier(), QueryError, statements(), InsertReceipt, client() (+23 more)

### Community 2 - "Api Connections"
Cohesion: 0.06
Nodes (13): create_app(), rag(), scoped_client(), flush(), configure_telemetry(), operation(), test_http_ingest_search_rag_features_and_authorization(), test_api_rejects_invalid_credential_configuration() (+5 more)

### Community 3 - "Knowledge Graph Connections"
Cohesion: 0.13
Nodes (12): fixture_graph(), test_artifact_cannot_escape_output_directory(), test_dangling_edge_even_with_updated_artifact_hash(), test_new_python_source_requires_refresh(), test_portable_graph_and_source_drift(), tool(), build(), check() (+4 more)

### Community 4 - "Core Connections"
Cohesion: 0.11
Nodes (11): main(), main(), main(), make_document(), test_async_real_round_trip_and_concurrent_reads(), test_database_denies_unprivileged_write_and_cross_tenant_reads(), test_exact_retrieval_filter_scope_version_and_delete(), test_point_in_time_features_do_not_leak_future_availability() (+3 more)

### Community 5 - "Adapters Connections"
Cohesion: 0.10
Nodes (10): test_langchain_rejects_unsupported_controls(), test_langchain_roundtrip_retriever_and_delete(), test_llama_rejects_unimplemented_search_options(), test_llama_roundtrip_filters_and_reference_delete(), TestEmbeddings, test_invalid_inputs_and_computation_failure_are_bounded(), test_offline_missing_model_is_actionable(), generator() (+2 more)

### Community 6 - "Documentation Connections"
Cohesion: 0.13
Nodes (10): check_links(), digest(), expected(), explain_config(), explain_python(), expression(), main(), python_context() (+2 more)

### Community 8 - "Http Limits Connections"
Cohesion: 0.12
Nodes (5): RequestSizeLimit, test_chunked_oversize_is_rejected_before_downstream_app(), test_disconnect_during_body_does_not_call_application(), test_non_http_scope_is_passed_through_unchanged(), test_small_exact_limit_and_empty_body_forward_once()

### Community 9 - "Ci Connections"
Cohesion: 0.09
Nodes (21): FABRIC_INTEGRATION, UV_CACHE_DIR, jobs, prototype, name, on, pull_request, push (+13 more)

### Community 10 - "Streaming Connections"
Cohesion: 0.12
Nodes (7): AmbiguousWriteError, document(), test_consumer_commits_only_after_database_ack_and_closes(), uncertain_write(), test_invalid_broker_records_never_commit(), test_publisher_reports_callback_failure_and_local_queue_error(), test_publisher_requires_delivery_acknowledgement()

### Community 11 - "Adapters Connections"
Cohesion: 0.15
Nodes (8): LocalLangChainEmbeddings, main(), main(), main(), LocalEmbedder, ExtractiveRag, test_extracts_preserve_sources_and_empty_state(), test_real_local_embeddings_and_rag()

### Community 12 - "Compose Connections"
Cohesion: 0.11
Nodes (18): condition, api, FABRIC_DEMO_TOKEN, N8N_BLOCK_ENV_ACCESS_IN_NODE, N8N_COMMUNITY_PACKAGES_ENABLED, N8N_DIAGNOSTICS_ENABLED, N8N_LOG_LEVEL, N8N_VERSION_NOTIFICATIONS_ENABLED (+10 more)

### Community 13 - "Otel Connections"
Cohesion: 0.12
Nodes (16): verbosity, exporters, debug, endpoint, exporters, receivers, protocols, metrics (+8 more)

### Community 15 - "Compose Connections"
Cohesion: 0.14
Nodes (14): KAFKA_ADVERTISED_LISTENERS, KAFKA_CONTROLLER_LISTENER_NAMES, KAFKA_CONTROLLER_QUORUM_VOTERS, KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS, KAFKA_HEAP_OPTS, KAFKA_INTER_BROKER_LISTENER_NAME, KAFKA_LISTENER_SECURITY_PROTOCOL_MAP, KAFKA_LISTENERS (+6 more)

### Community 16 - "Architecture Connections"
Cohesion: 0.29
Nodes (9): Exact cosine retrieval and retained sources, Python-only optional generation surface, Filtered ANN recall against exact results, R04 Scoped vector retrieval, R06 Local embeddings and cited RAG, Pinned CPU-local embedding artifacts, Bounded retrieval and ANN experiment evidence, Separate optional Python Ollama generation (+1 more)

### Community 17 - "Compose Connections"
Cohesion: 0.20
Nodes (10): build, depends_on, mem_limit, ports, profiles, context, dockerfile, condition (+2 more)

### Community 18 - "Knowledge-Graph Connections"
Cohesion: 0.31
Nodes (4): Portable source and artifact freshness checks, Pinned isolated Graphify environment, Manual code and document refresh workflow, Repository knowledge graph navigation artifacts

### Community 19 - "Testing Connections"
Cohesion: 0.25
Nodes (9): Python 3.12 and uv toolchain, Prototype 0.1.0 delivery, Reproducible contributions, Comparable direct-client benchmark protocol, R08 Reproducible developer experience, Layered acceptance and quality gates, Source-hashed line-by-line walkthrough, Successful independent Linux verification (+1 more)

### Community 20 - "Api Connections"
Cohesion: 0.31
Nodes (8): FabricClient synchronous SDK contract, Explicit-schema tabular conversions, SDK-centered dependency direction, Complete blueprint source traceability, R01 Typed sync and async query/insert, R03 Pandas NumPy Arrow conversion, SDK CLI and authenticated API journey, Documentation map

### Community 21 - "Architecture Connections"
Cohesion: 0.25
Nodes (7): In-process Python components and local container services, R05 LangChain and LlamaIndex adapters, R10 Streaming and orchestration, Composed framework vector-store adapters, Finite historical-feature scheduler, Headless n8n ingest-search-extract workflow, Overall application runtime architecture

### Community 22 - "Technology Connections"
Cohesion: 0.25
Nodes (5): Local vendor-neutral prototype boundaries, Bounded payload-free diagnostics, R11 Payload-free telemetry, Opt-in OTLP spans and metrics, Private vulnerability reporting

### Community 23 - "Compose Connections"
Cohesion: 0.25
Nodes (7): image, mem_limit, ports, profiles, name, services, kafka

### Community 24 - "Compose Connections"
Cohesion: 0.25
Nodes (8): cpus, environment, image, mem_limit, ports, volumes, CLICKHOUSE_SKIP_USER_SETUP, database

### Community 25 - "Api Connections"
Cohesion: 0.33
Nodes (5): Tenant-bound domain HTTP API, Authenticated tenant and administrative trust boundaries, Server-controlled tenant authorization, AI Integration Fabric, Public bug feature and question channels

### Community 26 - "Api Connections"
Cohesion: 0.33
Nodes (4): Validated FabricConfig contract, Isolated local service lifecycle, R02 Batching and concurrency bounds, R07 Reliability and tenant security

### Community 27 - "Compose Connections"
Cohesion: 0.29
Nodes (7): environment, FABRIC_API_TOKENS, FABRIC_DIMENSIONS, FABRIC_HOST, FABRIC_MODEL_VERSION, FABRIC_PORT, OTEL_EXPORTER_OTLP_ENDPOINT

### Community 28 - "Compose Connections"
Cohesion: 0.57
Nodes (7): healthcheck, healthcheck, interval, retries, test, timeout, healthcheck

### Community 29 - "Compose Connections"
Cohesion: 0.29
Nodes (7): command, image, mem_limit, ports, profiles, volumes, collector

### Community 30 - "Architecture Connections"
Cohesion: 0.40
Nodes (4): Validated public records and identities, Versioned tenant and model document identity, R09 Historical feature retrieval, End-to-end ingestion retrieval and feature flows

## Knowledge Gaps
- **12 isolated node(s):** `ai-integration-fabric`, `Prototype 0.1.0 delivery`, `Comparable direct-client benchmark protocol`, `Bounded payload-free diagnostics`, `R02 Batching and concurrency bounds` (+7 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 244 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FabricClient` connect `Client Connections` to `Types Connections`, `Api Connections`, `Knowledge Graph Connections`, `Core Connections`, `Adapters Connections`, `Langchain Connections`, `Streaming Connections`, `Adapters Connections`, `Concurrency Connections`, `Api Connections`, `Architecture Connections`?**
  _High betweenness centrality (0.345) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `FabricClient` (e.g. with `main()` and `main()`) actually correct?**
  _`FabricClient` has 23 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ai-integration-fabric`, `Prototype 0.1.0 delivery`, `Comparable direct-client benchmark protocol` to the rest of the system?**
  _12 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Types Connections` be split into smaller, more focused modules?**
  _Cohesion score 0.05087719298245614 - nodes in this community are weakly interconnected._
- **Why does `services` connect `Compose Connections` to `Types Connections`, `Compose Connections`, `Compose Connections`, `Compose Connections`, `Compose Connections`?**
  _High betweenness centrality (0.209) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `Document` (e.g. with `main()` and `main()`) actually correct?**
  _`Document` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `Client Connections` be split into smaller, more focused modules?**
  _Cohesion score 0.0554954954954955 - nodes in this community are weakly interconnected._
## Integrity notes

The normalized graph has no dangling endpoints. Raw extraction reports 252 unresolved references and 56 potential parallel-edge collapses in the undirected navigation graph. `extraction.json` preserves the original records; `diagnostics.json` records counts. This index is not a complete runtime call graph.

## Extraction accounting

Semantic extraction was performed by the assistant. Host-agent token counts are unavailable; zero counters mean unreported usage, not zero token consumption. No external model API was called.
