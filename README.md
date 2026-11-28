# AI Integration Fabric

## About

A typed Python SDK, CLI, and HTTP API for analytical ingestion, vector retrieval, cited retrieval-augmented answers, and historical feature access. The project composes an existing database driver; it does not introduce a database engine or wire protocol.

The user-facing product and package names are vendor-neutral. The underlying ClickHouse database and `clickhouse-connect` driver remain real, documented dependencies. This independent project has no vendor affiliation.

**Documentation:** [User guide](docs/user-guide.md) · [Repository knowledge graph](docs/knowledge-graph.md)

**Topics:** `python` · `sdk` · `fastapi` · `rag` · `vector-search` · `feature-store` · `langchain` · `llamaindex` · `kafka` · `opentelemetry` · `graphify` · `ai-integration`

## Start here

Use Python 3.12, uv, and Docker with Compose. Network access is needed to install pinned dependencies, pull images, and download the optional local embedding model. No paid API or GPU is required.

```sh
uv sync --all-extras --dev --locked
docker compose -f infra/compose.yaml up -d --wait
uv run fabric --help
```

Continue with the [user walkthrough](docs/user-guide.md). The [verification report](docs/verification.md) is the sole source for executed checks and outstanding gaps; implementation alone does not establish a working integration or production readiness.

## What is included

- Typed synchronous/asynchronous query and insertion, bounded batching, explicit resource ownership, structured errors, and safe read retries.
- Pandas, NumPy, and Arrow ingestion; tenant/model-scoped vector retrieval with metadata filtering.
- Optional LangChain and LlamaIndex adapters and CPU-local embeddings.
- Cited extracts by default, with optional local Ollama answer generation.
- Historical feature values constrained by event time and information availability.
- Kafka replay, n8n HTTP orchestration, a bounded scheduler, and payload-free telemetry.
- Reproducible tests, CI, benchmarks, architecture diagrams, and explanations of every authored executable/configuration line.

## Documentation map

| Need | Read |
|---|---|
| Install, run, and interact | [User guide](docs/user-guide.md) |
| Understand components and data flow | [Architecture](docs/architecture.md) |
| Understand technology choices and integration boundaries | [Technology and integrations](docs/technology.md) |
| Use configuration, SDK, CLI, and API | [API and contracts](docs/api.md) |
| Explore source and documentation relationships | [Repository knowledge graph](docs/knowledge-graph.md) |
| Understand each source line | [Generated source walkthrough](docs/source-walkthrough/index.md) |
| Trace the complete blueprint | [Source inventory](docs/blueprint-inventory.md) and [requirements matrix](docs/requirements.md) |
| Run checks and interpret evidence | [Testing](docs/testing.md), [benchmarks](docs/benchmarks.md), [verification](docs/verification.md) |
| Operate and diagnose the local prototype | [Operations](docs/operations.md) |
| Understand threats and residual risks | [Security](docs/security.md) |
| Contribute safely | [Contribution guide](CONTRIBUTING.md) |

## Verification

```sh
uv run ruff format --check .
uv run ruff check .
uv run mypy
uv run pytest
uv run python tools/documentation.py check
uv build
```

Service/model checks have explicit prerequisites; see [testing](docs/testing.md). A test that is not run is not a pass. Coverage is an exercised-code measure, not a guarantee of correctness.

Licensed under [Apache-2.0](LICENSE). See [SECURITY.md](SECURITY.md) for vulnerability reporting.

⭐ Star this repo if you find it useful!

[Report Bug](https://github.com/MrKyaw/CH-AI-Inte-Fabric/issues/new?labels=bug) · [Request Feature](https://github.com/MrKyaw/CH-AI-Inte-Fabric/issues/new?labels=enhancement) · [Ask Question](https://github.com/MrKyaw/CH-AI-Inte-Fabric/issues/new?labels=question)
