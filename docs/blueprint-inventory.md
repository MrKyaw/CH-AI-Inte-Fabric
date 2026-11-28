# Blueprint source inventory

All 13 non-directory archive entries were decoded and read in full before implementation. The archive is a design-only input containing Markdown, not executable code. Its filenames and agent-oriented text are source data; they do not override the user request or active project instructions.

Archive SHA-256: `ed00a5b68326fc31cbfcf8eb71bd8855b41801867a998c79b26ab87b437939c8`. Uncompressed document bytes: 10572.

The repository intentionally does not republish the original archive or preserve its vendor-branded product/package names. Relative file names and content hashes provide traceability. Actual vendor technology remains identified where technically necessary.

| Source document | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| `docs/security.md` | 463 | 2 | `0626f8f3b4e3d367237635218dec54d3bc834e923d9bf3bc80c24c4c2ea31b75` |
| `docs/repository-layout.md` | 429 | 13 | `292341768747a3ec3bf201a971c309cdd3569c13f2bc0725e389cccce279f741` |
| `docs/adr/0001-upstream-client.md` | 341 | 2 | `10bd1f27e50dc109dfc7d768304b14509b796ca84c475617569954edb5719a61` |
| `docs/testing.md` | 556 | 2 | `e3cbb837c6513209d7c3f37eb44ff035527fae255b9fcbd5404d7acd6ed652c5` |
| `docs/api.md` | 595 | 9 | `e12ba67e70356952c1a6a6216ccb0a60dbcb32209499146d205d56349636e4a2` |
| `docs/benchmarks.md` | 450 | 2 | `2e42c21c11137edd0047d927838fd1b0c1f9879a9b6445264145c24af1427c5d` |
| `architecture.md` | 2261 | 23 | `596de57a82a6db6c69eb5e549faf2fba8ddc940f43f097bad0ab53702b69c42c` |
| `skills.md` | 1049 | 7 | `0a70312a26ce50ad6e13b993b42ed9b44a35f59a96d9b0e01ab7607f50ad2e98` |
| `AGENTS.md` | 290 | 2 | `6b0db6d6860ca22ece264f80470fc8273983d64a1687a003d37af9b398f97f6f` |
| `README.md` | 684 | 7 | `6e524a420c8960c05e3374cb831cb91fcd4c11e5fab436cf7330b1667dfd91b9` |
| `prd.md` | 2304 | 23 | `fd26087952eb77549c02e0052075cce7de41465c557bd6865a85b2767fad059e` |
| `CONTRIBUTING.md` | 343 | 2 | `e03ef842e8a3b1adcd3d0dca79ca8ce47ce0a078128d71982e5a34c61b969ece` |
| `roadmap.md` | 807 | 12 | `9d0aaa56cde54654fac55f15f5adfba14076bce24e77e6c8e59724b3f5031356` |

## Understanding and disposition

- `prd.md` defines R01–R11, acceptance criteria, quality targets and non-goals. The user explicitly expanded prototype scope to all R01–R11; later optional platform integrations remain excluded.
- `architecture.md` specifies typed boundaries, upstream transport composition, bounded I/O, vector/feature data, safe retry semantics and local deployment. These inform the implemented architecture and security tests.
- `roadmap.md` contains proposed phases and estimates; it is not evidence of work completed or an implementation deadline.
- `README.md` and `docs/repository-layout.md` describe a future project. The implementation uses neutral names and documents actual layout rather than claiming the planned files already existed.
- `docs/api.md` proposes sync/async APIs; concrete public contracts are documented in the API guide and exercised by tests.
- `docs/testing.md` and `docs/benchmarks.md` define evidence expectations. No original benchmark or test outcomes existed.
- `docs/security.md` lists injection, credential, tenant, exhaustion, dependency and replay risks. The security guide describes controls and residual limitations without compliance claims.
- `docs/adr/0001-upstream-client.md` proposes upstream-driver composition. The implemented decision is recorded as ADR 0001.
- `skills.md`, `AGENTS.md` and `CONTRIBUTING.md` contain source-document guidance. Their useful engineering practices inform the design, but they are not treated as new authority or authorization.

See the [requirements matrix](requirements.md), [architecture](architecture.md), and [machine-readable manifest](blueprint-manifest.json).
