# Local user walkthrough

This guide describes the local SDK/CLI/API prototype. Use synthetic example data and isolated containers. The [verification report](verification.md) records which steps have actually been executed; the presence of an example is not evidence that a service ran.

## 1. Install and start the database

Install Python 3.12, uv, Docker, and Docker Compose using their official installers. Then, from the repository root:

```sh
uv sync --all-extras --dev --locked
docker compose -f infra/compose.yaml up -d --wait
uv run fabric --help
uv run fabric init
```

The database listens on loopback port `18123`; application configuration defaults to database `fabric` and tenant `demo`. Initialization is administrative: use it only against this disposable local stack. If the Docker socket is unavailable, start the Docker engine or resolve the host's sandbox access before claiming any integration success.

## 2. Understand the interaction surfaces

| Surface | User interaction | Feedback |
|---|---|---|
| SDK | Call Python methods in a context manager | Typed results or structured exceptions |
| CLI | Run `fabric` subcommands | JSON/console output, explicit exit status, help on invalid arguments |
| HTTP | Call bounded domain endpoints with a bearer credential | Validated JSON responses and OpenAPI documentation |
| Framework adapter | Supply the SDK-backed vector store to LangChain/LlamaIndex | Framework-native documents/nodes retaining source IDs |
| n8n | Import the workflow, provide local API URL and credential, execute | Node execution results or an actionable HTTP error |
| Kafka consumer | Produce events with stable IDs, run bounded consumption | Acknowledged processing, committed offsets, replay-safe logical records |

Begin with explicit vectors to test database behavior independently of model downloads. Use local embeddings when evaluating semantic retrieval quality. These are different acceptance scenarios.

## 3. Insert and retrieve through Python

The following uses a three-dimensional synthetic identity model to make expected ranking obvious. Use the same model identity and dimensions for both ingestion and retrieval. This tests storage/ranking mechanics; it is not a semantic-model quality experiment.

```python
from ai_fabric import Document, FabricClient, FabricConfig

config = FabricConfig(dimensions=3, model_version="synthetic-demo-v1")
with FabricClient(config) as client:
    receipt = client.insert_documents(
        [
            Document(
                tenant_id="demo",
                document_id="guide",
                chunk_id="0",
                text="Historical features require both event and availability cutoffs.",
                embedding=[1.0, 0.0, 0.0],
                model_version="synthetic-demo-v1",
                metadata={"topic": "features"},
            )
        ]
    )
    assert receipt.rows == 1
    hits = client.search_vectors([1.0, 0.0, 0.0], metadata={"topic": "features"})
    assert hits[0].document.document_id == "guide"
```

The source ID and text should return with a similarity near 1 for identical vectors. An empty result is valid when no authorized document matches. A dimension/model mismatch is a validation failure, not an empty search.

CLI equivalents accept a JSON array file or explicit vector. Create a disposable synthetic fixture and run:

```sh
mkdir -p .runtime
cat > .runtime/documents-demo.json <<'JSON'
[{"tenant_id":"demo","document_id":"cli-guide","text":"Historical features require event and availability cutoffs.","embedding":[1,0,0],"model_version":"synthetic-demo-v1","metadata":{"topic":"features"}}]
JSON
FABRIC_DIMENSIONS=3 FABRIC_MODEL_VERSION=synthetic-demo-v1 uv run fabric ingest .runtime/documents-demo.json
FABRIC_DIMENSIONS=3 FABRIC_MODEL_VERSION=synthetic-demo-v1 uv run fabric search --vector '[1,0,0]' --k 2
FABRIC_DIMENSIONS=3 FABRIC_MODEL_VERSION=synthetic-demo-v1 uv run fabric rag --vector '[1,0,0]' --k 2
```

Ingestion returns an acknowledged-row/batch receipt. Search returns hits with source IDs and scores. RAG returns numbered extracts plus the same source records. Run `--help` for each interface:

```sh
uv run fabric ingest --help
uv run fabric search --help
uv run fabric rag --help
```

## 4. Run local semantic retrieval and cited answers

Install the `embeddings` extra (already included by `--all-extras`). First use downloads the configured CPU model into the model library's cache. Record the model identifier, data seed, and evaluation fixture; avoid mixing embedding versions.

Run the local-model demonstration and evaluation:

```sh
uv run python examples/rag.py
uv run python examples/evaluate_rag.py
```

The demonstration prints cited passages and full source records. The evaluation writes `.runtime/rag-evaluation.json` with the project-authored corpus, four questions, expected/retrieved source IDs, scores, and hit rates. That tiny fixture is an integration check, not a general semantic-quality guarantee.

Optional Ollama generation requires a running local service and explicitly available model; it does not contact a paid API or silently change to a remote provider. Through Python, use `OllamaGenerator(model="your-installed-local-model").generate(question, sources)` from `ai_fabric.rag`, supplying previously retrieved `SearchHit` records. The generator permits only a localhost HTTP endpoint, bounds timeout/output tokens, and returns `mode="generated"`. The CLI/API RAG operations remain extractive.

For an unknown/unanswerable question, inspect retrieval relevance and do not treat a fluent response as evidence. Source presence alone does not establish generated-answer factuality.

## 5. Retrieve features without future leakage

```python
from datetime import UTC, datetime
from ai_fabric import FabricClient, FabricConfig, FeatureEvent

at = datetime(2025, 1, 2, tzinfo=UTC)
with FabricClient(FabricConfig()) as client:
    client.insert_features(
        [
            FeatureEvent(
                tenant_id="demo",
                entity_id="account-1",
                feature_name="activity",
                event_time=datetime(2025, 1, 1, tzinfo=UTC),
                available_at=datetime(2025, 1, 1, 1, tzinfo=UTC),
                value=3.0,
                event_id="activity-2025-01-01",
                version=1,
            )
        ]
    )
    values = client.get_features_as_of(
        "account-1", ["activity", "unknown"], at=at, max_age_seconds=3600
    )
    assert values[0].value == 3.0 and values[0].stale
    assert values[1].value is None
```

Both temporal conditions apply: the event must have happened and been available by the requested cutoff. Missing values remain explicit. The CLI offers `features-load` and `features-as-of`; their help documents JSON input and timestamp syntax.

## 6. Use the HTTP API

Provide `FABRIC_API_TOKENS` through the runtime environment as a JSON credential-to-tenant mapping. Use a private local value; do not commit credentials or paste them into logs. A caller cannot choose a different tenant by changing its document payload.

```sh
uv run fabric serve --help
uv run fabric serve
```

The default server is `http://127.0.0.1:18080`; open `/docs` for interactive requests and schemas. `/health` checks process health and `/ready` checks authenticated readiness. Authenticate before invoking domain endpoints. Authentication failure, malformed input, forbidden tenant, unavailable database, and queue saturation are separate failure states; preserve their status and correlation identifiers when reporting a bug.

Requests larger than 4 MiB return 413 before JSON parsing; send smaller batches instead. The app admits at most `max_concurrency` authenticated database operations at once and returns 503 immediately when full. Reduce concurrency or use bounded backpressure; the HTTP service does not queue overloaded work. `/health` is a process probe and does not require a database-operation slot.

With the runtime token mapping available in the caller's environment, this Python interaction uses a credential without printing it:

```python
import json
import os
import httpx

tokens = json.loads(os.environ["FABRIC_API_TOKENS"])
token = next(iter(tokens))
headers = {"Authorization": "Bearer " + token}
response = httpx.get("http://127.0.0.1:18080/ready", headers=headers, timeout=15)
response.raise_for_status()
assert response.json() == {"status": "ready"}
```

For document/search requests, use the envelopes in the [HTTP API guide](api.md#http-api). The server's vector/model configuration must match the payload. `/health` alone does not prove that a credential, schema, model, or document journey works.

## 7. Exercise optional integrations

Read `infra/compose.yaml` for the exact optional profile names and ports before starting them. Start Kafka with:

```sh
docker compose -f infra/compose.yaml --profile streaming up -d --wait
```

The broker's host endpoint is `127.0.0.1:19092`. Kafka and n8n integrations need the real services; import-only tests do not validate them. Use the examples supplied in the repository and the [testing guide](testing.md) to run end-to-end checks.

For streaming replay, preserve `event_id` and `version` across retries. Interrupting the consumer between insert acknowledgement and offset commit should replay the event without creating a new logical identity. This remains at-least-once processing, not a transactional exactly-once guarantee.

For n8n, import `examples/n8n-workflow.json`. The supplied workflow calls `http://api:18080` in the Compose network, uses a three-dimensional synthetic model named `test`, and reads its credential from `FABRIC_DEMO_TOKEN`. Its API service must use matching dimensions/model, map that credential to tenant `demo`, and contain the initialized schema. Execute the manual trigger and inspect the ingest → search → cited-extract nodes.

The supplied Compose workflow runs headlessly. Start its API and execute the verification helper:

```sh
uv run fabric init
docker compose -f infra/compose.yaml --profile workflows up --build -d --wait api
uv run python tools/verify_workflow.py
```

`infra/run-workflow.sh` first executes `n8n import:workflow --input=/workflows/demo.json`, then `n8n execute --id=fabric-demo --rawOutput`. Execution uses the imported workflow ID; there is no `execute --file` step. Only manual-trigger and HTTP-request node types are enabled, and community packages/diagnostic notifications are disabled for this bounded demonstration.

The helper checks the actual final execution response for the expected `n8n-example` source and extract text, rather than relying on process exit status. It stores a sanitized summary in `benchmarks/results/n8n.json` and a local raw execution log under `.runtime`. On failure it collects logs and stops only its fixed ephemeral check container. Never use private payloads with this public synthetic workflow/logging path.

When instead running the API on the host, change the workflow to the host address reachable from n8n. A container's `localhost` refers to itself; use the appropriate documented host gateway address and bind policy rather than assuming host loopback is reachable. Keep development credentials private and local.

Run finite scheduler and adapter examples against the initialized database:

```sh
uv run python examples/scheduler.py --iterations 3 --interval 1
uv run python examples/adapters.py
uv run python examples/kafka.py
```

Kafka requires its optional broker profile first. The scheduler prints feature results for each finite iteration, including missing values. Telemetry records operation names/status/durations rather than request contents. Optional exporters require their documented endpoint.

To observe OTLP traces/metrics locally:

```sh
docker compose -f infra/compose.yaml --profile telemetry up -d --wait
OTEL_EXPORTER_OTLP_ENDPOINT=http://127.0.0.1:14318 FABRIC_DIMENSIONS=3 FABRIC_MODEL_VERSION=synthetic-demo-v1 uv run fabric search --vector '[1,0,0]' --k 1
docker compose -f infra/compose.yaml logs --tail 40 collector
```

The optional `telemetry` extra is included in the all-extras installation. The CLI configures exporters only when the endpoint environment variable is present. Collector debug logs should contain operation observations rather than document/SQL payloads. This local collector is not a production dashboard or alerting stack.

For the containerized synthetic API, initialize the database first, then start:

```sh
docker compose -f infra/compose.yaml --profile app up -d --build --wait
```

The container API uses dimensions 3, model `test`, and a published local fixture credential; it does not inherit the host CLI's default embedding-model identity. See the [API contract](api.md#http-api) before submitting payloads. Never expose the fixture credential outside the isolated local example.

## 8. Verify and stop

Follow [testing](testing.md) and [benchmarks](benchmarks.md), then read the resulting [verification report](verification.md). Stopping containers keeps any declared persistent volumes unless you explicitly remove them:

```sh
docker compose -f infra/compose.yaml down
```

Volume deletion is destructive and is not part of the normal walkthrough. See [operations](operations.md) for reset, diagnosis, and credential boundaries.
