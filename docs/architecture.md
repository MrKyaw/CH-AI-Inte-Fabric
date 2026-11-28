# Architecture and system flows

The prototype serves engineers who need repeatable analytical/AI workflows without writing database glue in every application. One Python package owns the domain behavior. SDK, CLI, and HTTP entry points reuse it; optional integration modules translate external contracts.

## System context

```mermaid
flowchart LR
    Engineer[Engineer or data scientist] --> CLI[fabric CLI]
    Python[Python application] --> SDK[Typed Python SDK]
    Workflow[n8n HTTP workflow] --> API[FastAPI and OpenAPI]
    Framework[LangChain or LlamaIndex] --> Adapter[Optional vector-store adapter]
    CLI --> SDK
    API --> SDK
    Adapter --> SDK
    SDK --> Bounds[Batching and bounded execution]
    Bounds --> Driver[Upstream database driver]
    Driver --> DB[(Analytical database)]
    Broker[Kafka] --> Consumer[Validated replay consumer]
    Consumer --> SDK
    SDK --> OTEL[OpenTelemetry metrics and spans]
    Embedding[Local embedding model] -->|Vectors through Python caller| SDK
    Python -. question and retrieved sources .-> Generator[Optional Python-only generator]
    Generator -. local HTTP .-> Ollama[Local Ollama]
```

The [README overall architecture](../README.md#overall-system-architecture) introduces these runtime components before the quickstart. The database and selected Kafka, n8n, and collector services run in local containers. Python callers and tools run on the host; FastAPI can run on the host or in its API container. Ollama is an optional separately configured local service accessed through Python. No public cloud, external model provider, or production deployment is required.

## Components and dependency direction

Configuration and validated records are the innermost contracts. The client uses those contracts and the transport. Retrieval, features, and orchestration compose the client. CLI/API/framework adapters translate requests into those same operations.

The base package does not import LangChain or LlamaIndex at startup. Optional groups keep their compatibility constraints out of the core API. Database-specific SQL remains inside SDK/schema behavior and documented integration code.

```mermaid
flowchart TD
    Entry[CLI, HTTP, framework adapter] --> Domain[Documents, features, RAG workflows]
    Domain --> Client[Sync or async Fabric client]
    Client --> Contracts[Config, validated records, typed results, errors]
    Client --> Transport[Driver lifecycle and parameter binding]
    Client --> Observe[Payload-free observations]
    Transport --> Store[(Database tables and access policies)]
```

## Ingestion and duplicate semantics

```mermaid
sequenceDiagram
    actor User
    participant Boundary as CLI/API/SDK boundary
    participant Client as Fabric client
    participant DB as Database
    User->>Boundary: Records or documents
    Boundary->>Boundary: Validate schema, tenant, bounds and vectors
    Boundary->>Client: Validated batch
    Client->>Client: Bound batch size and identifier syntax
    Client->>DB: Parameterized insert via upstream transport
    alt acknowledged
        DB-->>Client: Success
        Client-->>User: Receipt with rows, batches and operation IDs
    else outcome uncertain
        Client-->>User: Ambiguous write error; reconcile before replay
    end
```

Documents carry tenant, document/chunk IDs, model version, vector, metadata, version, and ingestion timestamp. The logical document identity includes tenant and model version. Storage uses `ReplacingMergeTree(version)` with explicit read-time resolution; background merging is not a uniqueness constraint. Conflicting same-version updates need deliberate producer discipline; do not assume an arbitrary last writer wins deterministically.

Feature events carry tenant, entity, feature name, event time, availability time, value, version, and event ID. Stable producer IDs make a replay recognizable. At-least-once delivery may leave physical duplicates until merging/read-time resolution.

## Retrieval and cited answers

```mermaid
flowchart TD
    Request[Question or query vector] --> Identity[Resolve tenant from trusted caller context]
    Identity --> Embed[Embed locally if text input]
    Embed --> Validate[Validate dimension and model version]
    Validate --> Filter[Apply tenant, model and metadata predicates]
    Filter --> Exact[Exact cosine search and stable ranking]
    Exact --> Hits[Typed source hits and source IDs]
    Hits --> Extract[Cited passages by default]
    Hits -. optional .-> Generate[Local LLM with retrieved context]
    Generate --> Answer[Answer and retained sources]
    Extract --> Answer
```

The embedding step is performed by Python callers or injected framework embedding providers. CLI and HTTP search/RAG requests accept vectors; their RAG routes return cited extracts. Optional generated answers use the separate Python `OllamaGenerator` with a question and retrieved sources.

Retrieved text is untrusted data. It cannot change authorization or execute SQL, shell commands, or tools. Default extract mode preserves the actual evidence. Optional generation can make mistakes; returning sources does not prove every generated assertion is supported.

Exact cosine search is the correctness baseline. ANN is an optional, version-gated experiment. A version string alone does not establish that an index was used; inspect the query plan and compare recall/latency against the exact result set.

## Historical features and leakage prevention

```mermaid
flowchart LR
    Events[Feature events] --> Tenant[Filter tenant and entity]
    Tenant --> EventCut[Keep event_time at or before requested time]
    EventCut --> Availability[Keep available_at at or before knowledge cutoff]
    Availability --> Rank[Resolve versions and select latest eligible event]
    Rank --> Fresh[Compute freshness and missing state]
    Fresh --> Result[Typed feature values with timestamps]
```

An event that happened yesterday but arrived tomorrow was not known today. Both cutoffs are necessary for historical training/evaluation. Missing values remain `None`; stale values remain distinguishable from missing and zero.

## Streaming and orchestration

```mermaid
sequenceDiagram
    participant Producer
    participant Kafka
    participant Consumer
    participant SDK
    Producer->>Kafka: Event with stable identifier and version
    Kafka->>Consumer: Message
    Consumer->>Consumer: Decode and validate payload
    Consumer->>SDK: Tenant-scoped ingestion
    SDK-->>Consumer: Acknowledged result
    Consumer->>Kafka: Commit progress after success
    Note over Kafka,Consumer: A crash before commit can replay a successful write
```

n8n calls typed HTTP endpoints with a runtime-provided API credential; it does not receive database administrator credentials. The scheduler invokes bounded application work and exits predictably. Neither component changes database delivery guarantees.

## Identity and trust boundaries

```mermaid
flowchart TD
    HTTP[HTTP request and bearer credential] --> Authenticate[Validate credential against server configuration]
    Authenticate --> Tenant[Server-controlled tenant identity]
    Tenant --> Payload[Validate request schema and limits]
    Payload --> SDK[Tenant-bound client]
    SDK --> Policy[Database runtime role and row policy]
    Policy --> Rows[Only allowed tenant rows]
    Admin[Explicit setup command] --> DDL[Separate administrative schema credentials]
```

The raw SQL SDK is for trusted application developers. It is not a tenant-safe SQL sandbox. The HTTP layer exposes bounded domain operations rather than arbitrary SQL. A privileged SDK credential can bypass application-layer scoping; least-privilege database roles and row policies are essential when tenants do not trust each other.

The HTTP boundary limits each body to 4 MiB before JSON parsing, including streamed/chunked input. A per-application semaphore bounds authenticated database requests using `max_concurrency`; overload returns 503 immediately. This admission bound includes client initialization/cleanup and is separate from the async SDK's bounded pending-work admission. It is not a global limit across multiple server processes.

## Failure and shutdown behavior

```mermaid
flowchart TD
    Operation[Submit operation] --> Capacity{Capacity available?}
    Capacity -- no --> Saturated[Explicit saturation/backpressure result]
    Capacity -- yes --> Execute[Execute within configured bounds]
    Execute --> Outcome{Outcome}
    Outcome -- transient read error --> Deadline{Retry budget and deadline remain?}
    Deadline -- yes --> Backoff[Bounded backoff]
    Backoff --> Execute
    Deadline -- no --> Failure[Structured failure]
    Outcome -- uncertain write --> Ambiguous[Ambiguous write; do not auto-retry]
    Outcome -- success --> Receipt[Typed result]
    Execute --> Cancel[Caller cancellation]
    Cancel --> Cleanup[Release admission and finish resource cleanup]
    Cleanup --> Caveat[Upstream work may still finish]
```

Cancellation of a Python await is distinct from stopping a server query or a thread. Shutdown must drain or finish owned work before closing its transport. Observe actual upstream behavior in tests; never promise a server-side stop without evidence.

If async context startup is cancelled or its transport constructor fails, the facade also cleans up its initialization/executor ownership before propagating the original failure. HTTP admission is similarly released on construction failures so an outage does not permanently consume request slots.

See [API contracts](api.md), [security](security.md), and [technology choices](technology.md) for detailed limits.
