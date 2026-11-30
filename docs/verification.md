# Verification record

Local verification completed for the initial prototype during the 2026-11-27–28 America/Toronto session. The full acceptance suite passed with no skipped tests. Results below describe this local environment and the declared synthetic scenarios; they are not a universal correctness guarantee or production-readiness claim.

Source identities are recorded in the [blueprint inventory](blueprint-inventory.md) and [locally generated source manifest](testing.md#local-source-walkthrough). Dependency versions are locked in `uv.lock`; service images are pinned by digest in `infra/compose.yaml`.

## Environment and executed checks

Host: macOS on ARM64, Python 3.12.13, Docker 28.3.2. Docker's VM had 4 GiB memory and eight CPUs. Container Python was 3.12.12. The database was 25.8.33.6, Kafka was 4.0.0, and n8n was 2.49.8. The [machine-readable environment record](../benchmarks/results/verification-environment.json) lists exact Python dependency/service versions. Database resource/query bounds are explained in the [technology guide](technology.md#local-resource-and-diagnostics-profile).

| Check | Observed result |
|---|---|
| Complete source archive review | All 13 Markdown documents decoded and read in full; archive/file hashes recorded |
| `FABRIC_INTEGRATION=1 .venv/bin/pytest --cov=ai_fabric --cov-report=term-missing --cov-report=xml --cov-fail-under=85 -q` | **63 passed, 0 skipped**, 112.81 seconds |
| Coverage | **95.95% combined line/branch coverage**, exceeding the 85% floor; 771/804 executable lines and 177/184 branches covered |
| Ruff lint | `ruff check .` passed |
| Ruff formatting | `ruff format --check .` passed; 110 files checked in the final check |
| Static types | `mypy` passed for 17 source files |
| Real storage and domain boundaries | Full suite exercised query/insert and tabular round trips, retrieval, tenant row policies, feature cutoffs/freshness, deadlines, unavailable server, concurrency, startup/shutdown/cancellation, overload and HTTP byte limits |
| Framework contracts | Pinned LangChain/LlamaIndex interfaces exercised with real database ingestion/retrieval |
| Local embeddings and RAG | Actual pinned CPU model executed; offline same-batch reproduction and source-preserving retrieval tested |
| Kafka replay | Real broker publish/consume/replay, stable logical identity and acknowledged processing exercised |
| n8n workflow | Real import and execution passed; four expected nodes and final `n8n-example` cited-extract response validated |
| Scheduler | Two iterations with zero interval completed; missing feature remained explicit `None` |
| Telemetry | Local collector debug output received one trace and one metric from a successful `SELECT 1` through the opt-in exporter; suite checked payload-free instrumentation |
| Build and clean installation | Final `uv build` passed; a fresh core-only wheel installation queried the real database successfully without NumPy or AI frameworks, including default `max_query_threads == 2` |
| Locked runtime dependency audit | 110 dependencies audited, **0 known reported vulnerabilities** in the final scan; raw [audit report](../benchmarks/results/dependency-audit.json) |
| Source documentation | Walkthrough generation/check and local Markdown destination validation passed; regenerate after executable/configuration changes |
| GitHub Actions | [Linux verification passed](https://github.com/MrKyaw/CH-AI-Inte-Fabric/actions/runs/46110640088) for runtime revision `74c3e8f`: all 63 tests, documentation, dependency audit, builds, core-only database access, API container, and actual n8n workflow; [raw CI record](../benchmarks/results/ci.json) |

The full-suite command used the already synchronized Python environment. Reproduction through uv is `FABRIC_INTEGRATION=1 uv run pytest --cov=ai_fabric --cov-report=term-missing --cov-report=xml --cov-fail-under=85 -q`, after starting the real database/Kafka and satisfying model-download prerequisites. See [testing](testing.md) for setup and focused commands.

## Model and retrieval evidence

The project-authored four-document/four-question evaluation measured hit@1 = 1.0 and hit@3 = 1.0. Raw [retrieval evaluation](../benchmarks/results/rag-evaluation.json) retains corpus text, questions, expected/retrieved IDs, and scores. The [model manifest](../benchmarks/results/model-manifest.json) records exact artifact hashes. Four synthetic questions are an integration fixture, not a general relevance/answer-quality benchmark.

Quantized inference can differ slightly between singleton and differently padded/batched calls; same-batch offline reproducibility uses tolerance. See the [numerical limitation](technology.md#local-embeddings-and-rag). No bit-identical cross-batch float guarantee is made.

## Benchmarks and optional ANN experiment

The [direct-client baseline](../benchmarks/results/local.json) used 10,000 seeded rows, batch size 1,000, concurrency one, three warmups, and 20 measured read repetitions per path:

| Path | Insert rows/s | Read p50 | Read p95 | Read p99 | Observed errors |
|---|---:|---:|---:|---:|---:|
| Direct driver | 25,283 | 4.44 ms | 46.85 ms | 258.14 ms | 0 |
| SDK | 79,740 | 6.70 ms | 14.61 ms | 16.16 ms | 0 |

Driver ran before SDK in a fixed order; cache/load effects were not randomized. Combined process peak RSS was 111,001,600 bytes and process CPU time 0.722226 seconds, not independent per-client memory/CPU. These observations do not establish a speed advantage or production capacity. Raw samples and protocol limits are in [benchmarks](benchmarks.md).

The initial filtered ANN experiment on 10,000 seeded 32-dimensional rows and 20 queries achieved mean recall@10 **0.805**, below the provisional 0.90 target. The [initial result](../benchmarks/results/ann-initial.json) is preserved. Increasing the fetch multiplier to three was then evaluated on a separate 20-query set using query seed 43: mean recall@10 **1.0**, with `target_met=true` in the [held-out result](../benchmarks/results/ann-heldout.json).

The query plan names `vector_idx` as a skip index but retains all five candidate granules. This does not establish a query-pruning or performance benefit. The result is limited to the declared small filtered dataset/query sets; it is not an ANN quality guarantee for other workloads.

## Failures retained and corrections

- Docker socket access was initially blocked by the sandbox. Real service checks ran only after access/resource configuration was resolved; mocks were not substituted as service evidence.
- Early resource pressure exposed server thread/pool limits and transport ownership cleanup paths. Local server/query limits and startup/HTTP admission regression tests were added before the final full-suite pass.
- An initial dependency audit reported 76 advisory findings with the earlier Pillow 11.3 dependency resolution. FastEmbed was updated to 0.9.1 and Pillow to 13.0.0; the final locked runtime scan reported zero known findings. This is time-bound advisory evidence, not a security certification.
- The first n8n attempt timed out during import after 300 seconds, before workflow assertions. Its [failure record](../benchmarks/results/n8n-first-attempt.json) is retained. Restricting enabled nodes to the manual trigger/HTTP request and disabling community packages allowed the actual workflow to run. The [successful record](../benchmarks/results/n8n.json) records all four nodes and the expected final source/mode.
- An ANN held-out setup attempt hit a 15-second socket timeout during index materialization under concurrent acceptance load; no recall was measured in that attempt. The [failure record](../benchmarks/results/ann-heldout-failed.json) is retained. The later isolated run used a 120-second timeout and produced the reported held-out measurements.

- The [initial Linux CI run](https://github.com/MrKyaw/CH-AI-Inte-Fabric/actions/runs/46109690442) passed all 60 original tests in 16.58 seconds, then rejected two generated pages because Python 3.12.3 printed f-strings differently from Python 3.12.13. The generator now preserves authored expression spelling, with three regression cases and checks under both patch versions. The [initial CI record](../benchmarks/results/ci-initial.json) retains the failure.
- A later local rerun passed 62 tests but failed Kafka replay: broker metadata advertised `localhost`, which intermittently resolved to IPv6 while the host port was bound on IPv4. The broker now advertises `127.0.0.1`; the replay assertion and deadline remain unchanged. The [failure record](../benchmarks/results/kafka-ipv6-failed.json) retains this observation.

## Unverified or excluded claims

Optional Ollama generation was contract-tested but not exercised with a real downloaded language model. Verified remote TLS behavior was not tested against an external live endpoint; local configuration/transport checks do not substitute for that test. The 100,000/1,000,000-row scales were not benchmarked. No production deployment, independent security review, cloud integration, compliance assessment, package release, or universal correctness guarantee is asserted.

The implementation and corrections were pushed to `main` as commits `9670223` and `74c3e8f`. Linux CI used Python 3.12.3 and passed the complete verification workflow for `74c3e8f`; the local full-suite result above used Python 3.12.13. The repository preserves the earlier failures and the successful follow-up rather than treating local and CI evidence as interchangeable. See [current branch workflow runs](https://github.com/MrKyaw/CH-AI-Inte-Fabric/actions/workflows/ci.yml) for later documentation-only revisions.
