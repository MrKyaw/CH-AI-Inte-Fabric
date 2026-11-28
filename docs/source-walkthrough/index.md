# Source walkthrough

Generated explanations of every authored executable/configuration line.

Source hashes and exact line counts bind these pages to the implementation. Blank lines and delimiters are included. Dependencies, model weights, lockfiles, runtime evidence, and Markdown prose are excluded.

The automated explanation names syntax, scope, and values. Read it alongside the architecture and API guides for design rationale; it does not replace review or prove correctness.

Regenerate with `python tools/documentation.py generate`; verify with `python tools/documentation.py check`.

- [`.dockerignore`](.dockerignore.md) — 11 lines.
- [`.github/workflows/ci.yml`](.github/workflows/ci.yml.md) — 43 lines.
- [`.gitignore`](.gitignore.md) — 17 lines.
- [`.graphifyignore`](.graphifyignore.md) — 13 lines.
- [`.python-version`](.python-version.md) — 1 lines.
- [`CODEOWNERS`](CODEOWNERS.md) — 3 lines.
- [`Dockerfile`](Dockerfile.md) — 9 lines.
- [`benchmarks/ann.py`](benchmarks/ann.py.md) — 104 lines.
- [`benchmarks/run.py`](benchmarks/run.py.md) — 108 lines.
- [`docs/blueprint-manifest.json`](docs/blueprint-manifest.json.md) — 98 lines.
- [`examples/adapters.py`](examples/adapters.py.md) — 50 lines.
- [`examples/evaluate_rag.py`](examples/evaluate_rag.py.md) — 97 lines.
- [`examples/kafka.py`](examples/kafka.py.md) — 32 lines.
- [`examples/n8n-workflow.json`](examples/n8n-workflow.json.md) — 72 lines.
- [`examples/rag.py`](examples/rag.py.md) — 38 lines.
- [`examples/scheduler.py`](examples/scheduler.py.md) — 29 lines.
- [`infra/compose.yaml`](infra/compose.yaml.md) — 92 lines.
- [`infra/database.xml`](infra/database.xml.md) — 24 lines.
- [`infra/otel.yaml`](infra/otel.yaml.md) — 16 lines.
- [`infra/run-workflow.sh`](infra/run-workflow.sh.md) — 5 lines.
- [`infra/users.xml`](infra/users.xml.md) — 12 lines.
- [`pyproject.toml`](pyproject.toml.md) — 64 lines.
- [`src/ai_fabric/__init__.py`](src/ai_fabric/__init__.py.md) — 41 lines.
- [`src/ai_fabric/adapters/__init__.py`](src/ai_fabric/adapters/__init__.py.md) — 1 lines.
- [`src/ai_fabric/adapters/langchain.py`](src/ai_fabric/adapters/langchain.py.md) — 110 lines.
- [`src/ai_fabric/adapters/llamaindex.py`](src/ai_fabric/adapters/llamaindex.py.md) — 137 lines.
- [`src/ai_fabric/api.py`](src/ai_fabric/api.py.md) — 144 lines.
- [`src/ai_fabric/cli.py`](src/ai_fabric/cli.py.md) — 86 lines.
- [`src/ai_fabric/client.py`](src/ai_fabric/client.py.md) — 317 lines.
- [`src/ai_fabric/concurrency.py`](src/ai_fabric/concurrency.py.md) — 123 lines.
- [`src/ai_fabric/config.py`](src/ai_fabric/config.py.md) — 48 lines.
- [`src/ai_fabric/embeddings.py`](src/ai_fabric/embeddings.py.md) — 68 lines.
- [`src/ai_fabric/errors.py`](src/ai_fabric/errors.py.md) — 27 lines.
- [`src/ai_fabric/http_limits.py`](src/ai_fabric/http_limits.py.md) — 38 lines.
- [`src/ai_fabric/py.typed`](src/ai_fabric/py.typed.md) — 0 lines.
- [`src/ai_fabric/rag.py`](src/ai_fabric/rag.py.md) — 100 lines.
- [`src/ai_fabric/schema.py`](src/ai_fabric/schema.py.md) — 22 lines.
- [`src/ai_fabric/streaming.py`](src/ai_fabric/streaming.py.md) — 116 lines.
- [`src/ai_fabric/telemetry.py`](src/ai_fabric/telemetry.py.md) — 61 lines.
- [`src/ai_fabric/types.py`](src/ai_fabric/types.py.md) — 90 lines.
- [`tests/conftest.py`](tests/conftest.py.md) — 42 lines.
- [`tests/contract/test_adapters.py`](tests/contract/test_adapters.py.md) — 137 lines.
- [`tests/contract/test_embeddings.py`](tests/contract/test_embeddings.py.md) — 32 lines.
- [`tests/contract/test_rag.py`](tests/contract/test_rag.py.md) — 93 lines.
- [`tests/contract/test_streaming.py`](tests/contract/test_streaming.py.md) — 141 lines.
- [`tests/integration/test_api.py`](tests/integration/test_api.py.md) — 150 lines.
- [`tests/integration/test_core.py`](tests/integration/test_core.py.md) — 244 lines.
- [`tests/integration/test_services.py`](tests/integration/test_services.py.md) — 89 lines.
- [`tests/unit/test_boundaries.py`](tests/unit/test_boundaries.py.md) — 146 lines.
- [`tests/unit/test_core.py`](tests/unit/test_core.py.md) — 378 lines.
- [`tests/unit/test_documentation.py`](tests/unit/test_documentation.py.md) — 43 lines.
- [`tests/unit/test_http_limits.py`](tests/unit/test_http_limits.py.md) — 85 lines.
- [`tests/unit/test_knowledge_graph.py`](tests/unit/test_knowledge_graph.py.md) — 74 lines.
- [`tools/documentation.py`](tools/documentation.py.md) — 447 lines.
- [`tools/knowledge_graph.py`](tools/knowledge_graph.py.md) — 257 lines.
- [`tools/verify_workflow.py`](tools/verify_workflow.py.md) — 94 lines.
