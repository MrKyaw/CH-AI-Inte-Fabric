# Testing and reproducible verification

The tests answer specific questions at different boundaries. Unit tests isolate local validation/error behavior; contract tests exercise the pinned interfaces; integration tests use the real database; service/model tests require actual optional dependencies. Read [verification](verification.md) for recorded execution.

## Environment

```sh
uv sync --all-extras --dev --locked
docker compose -f infra/compose.yaml up -d --wait
```

Run commands from the repository root. Do not use a shared database or real customer data. The supported interpreter is Python 3.12. Lockfile/image versions, synthetic fixture seeds, and recorded service configuration define the test environment.

## Quality checks

```sh
uv run ruff format --check .
uv run ruff check .
uv run mypy
uv run pytest
uv run pytest tests/unit/test_core.py
uv run python tools/documentation.py generate
uv run python tools/documentation.py check
uv build
```

The scoped pytest command supports iteration; the full suite is still required for the final result.

The default test run does not opt into the real database. Fixtures skip database-dependent scenarios unless `FABRIC_INTEGRATION=1`. To exercise all mandatory database, broker and model checks after their prerequisites are ready:

```sh
docker compose -f infra/compose.yaml --profile streaming up -d --wait
FABRIC_INTEGRATION=1 uv run pytest
```

The final local acceptance/coverage invocation was:

```sh
FABRIC_INTEGRATION=1 uv run pytest --cov=ai_fabric --cov-report=term-missing --cov-report=xml --cov-fail-under=85 -q
```

This run can download the embedding model and needs the real Kafka broker at loopback port 19092. For focused iteration, `FABRIC_INTEGRATION=1 uv run pytest tests/integration/test_core.py` exercises database behavior; `FABRIC_INTEGRATION=1 uv run pytest tests/integration/test_services.py` exercises broker/model scenarios. Keep their outcomes distinct from the default run's skipped prerequisites.

## Local source walkthrough

Generated pages under `docs/source-walkthrough/` and their `manifest.json` stay local and are ignored by Git. They are absent from fresh clones. Generate them after every code/configuration edit and before checking documentation:

```sh
uv run python tools/documentation.py generate
uv run python tools/documentation.py check
```

Open `docs/source-walkthrough/index.md` locally after generation. CI generates the same output before checking it; these pages are not committed or uploaded. Source excerpts retain required technical identifiers, including upstream dependency names.

The generator preserves authored expression spelling instead of relying on patch-specific AST f-string printing; regressions cover this boundary. It is checked under Python 3.12.3 and 3.12.13. The generator explains each authored line, binds it to its source SHA-256 and line count, detects missing/stale/orphaned walkthroughs, and checks local Markdown destinations. External links require network review. Generated explanatory prose describes syntax/context and complements the design guides; it does not prove the code is correct.

## Required behavior groups

| Group | Important assertions |
|---|---|
| Configuration | Known fields only, bounded capacities/timeouts, safe identifier syntax, remote TLS requirement, credential redaction |
| Lifecycle | Sync/async contexts close owned resources; repeated close is safe; use-after-close fails; startup construction/cancellation and pending/active shutdown clean up |
| Ingestion | Parameter binding, bounded batch size, empty inputs, width mismatches, earlier-batch acknowledgements, uncertain later writes |
| Conversions | Explicit schema; null, timestamp, numeric and array round trips; wrong shape/type errors |
| Concurrency | Active/pending limits, overload visibility, task cancellation, queue saturation, no transport closure during still-running work |
| Reliability | Unavailable server, transient read retry, permanent rejection, expired budget, no automatic ambiguous-write replay |
| Vectors | Dimensions, finite/nonzero values, model identity, exact expected ranking, metadata/tenant filtering, deterministic ordering |
| Features | Both historical cutoffs, late arrival, future events, versions, missing values, zero distinct from missing, stale threshold |
| Adapters | Framework-native records and scores, required public methods, metadata semantics, lifecycle, real storage round trip |
| RAG/model | Actual local model, evaluation fixtures, source IDs, citation integrity, empty retrieval and missing model/service |
| HTTP/CLI | Valid requests, credential/tenant denial, malformed payloads, 4 MiB known/chunked body limit, capacity503, initialization-failure capacity release, exit/status behavior |
| Streaming | Stable event IDs, duplicate replay, processing failure before offset commit, bounded run and shutdown |
| Orchestration | Imported and executed n8n workflow against the API; scheduler count/bounds and failure visibility |
| Telemetry | Success/failure spans, batch metrics, durations, payload/credential absence |
| Supply chain | Locked install, compatible extras, vulnerability/license review, build and installable artifacts |

## Live-service evidence

Start optional Compose profiles only when needed, using their exact names in `infra/compose.yaml`. The `streaming` profile starts the Kafka broker. Record the service versions and commands. A service health check is necessary but not sufficient: exercise its actual application journey.

For Kafka, produce known stable-ID events, consume them, replay them, and query logical results. For n8n, execute the imported workflow and confirm its HTTP result in the database. For embeddings, run inference with the declared downloaded model and evaluate retrieval against a known expected-source fixture. Ollama generation and ANN remain optional experiments and must be labeled separately.

The headless n8n acceptance command is `uv run python tools/verify_workflow.py` after its container API is healthy. It imports the workflow then executes its ID, parses the final response, and asserts expected source/text instead of counting an exit code as success. See the [user walkthrough](user-guide.md#7-exercise-optional-integrations) for setup and log boundaries.

Tests may mark service/model prerequisites, but a skipped check cannot be counted as acceptance evidence. If the host blocks Docker/network access, preserve the failure and resolve the environment rather than replacing integration checks with mocks.

Model reproducibility assertions use the same input batching and tolerance. Quantized inference can differ slightly across batch/padding shapes; compare semantic ranking separately rather than requiring bit-identical singleton/batched output. The [technology guide](technology.md#local-embeddings-and-rag) records this numerical limitation.

## Coverage, build and security

Measure core branch coverage at the declared floor of 85% or more. Coverage does not imply exhaustive input coverage. Keep fault/security assertions even if they expose difficult paths. Do not loosen checks, alter expected results, or hide modules to make the percentage green.

Build wheel and source distribution, then install the wheel in a fresh environment and invoke the CLI/import smoke checks. Run dependency auditing against the locked environment, record advisory identities and dispositions, and avoid claiming vulnerability-free software from a single scan.

## Recording results

Record exact commands, revision/source identity, environment, pass/fail/skip status, coverage, and any limitations in [verification](verification.md). Preserve raw benchmark JSON/CSV and failed runs when they influence conclusions. CI results are separate from local results and must be checked for the pushed revision.
