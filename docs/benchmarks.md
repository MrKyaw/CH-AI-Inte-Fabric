# Benchmark protocol and interpretation

The benchmark compares the SDK with the direct upstream client on the same local server, schema, data, settings, and hardware. It measures the incremental SDK path; it does not establish production capacity or general superiority.

## Protocol before measurement

- Record interpreter, dependency and server versions, operating system, CPU, memory, workload seed, source revision, batch size, concurrency, and server settings.
- Use project-authored/synthetic data and isolated tables. Keep initialization, data loading, warmup, and measured repetitions separate.
- Run at 10,000 rows first, then 100,000 and 1,000,000 only when resources permit. An omitted scale is unmeasured, not implicitly supported at the same performance.
- Alternate or clearly report execution order and repeat enough times to show variance. Retain failed attempts and error counts.
- Compare equivalent operations and acknowledgement semantics. Disable accidental asynchronous server-insert differences between paths.

## Measurements

Record elapsed time, rows/second, latency p50/p95/p99, sample/repetition count, failures/error rate, process CPU use and peak RSS. Keep raw samples in JSON/CSV; summaries must be reproducible from those samples. Report the platform-specific interpretation of memory units and whether child processes are included.

For vector retrieval, compare returned document IDs with the exact cosine baseline at k=10, including matching filters and tenant/model scope. Recall is the intersection size divided by the expected baseline size for each query, then aggregated over the declared query set. Record the dataset, dimensions, model identity, seed, query count, index parameters, query plan and whether an ANN index was actually used.

The optional ANN recall target is at least 0.90 at k=10 on the declared dataset. Do not infer ANN use from a server version alone, and do not count an exact fallback as an ANN success. Record filtered/unfiltered latency separately.

## Reproduction and results

Run the direct-client baseline after initializing the local schema:

```sh
uv run python benchmarks/run.py --rows 10000 --repetitions 20 --output benchmarks/results/local.json
```

The output contains both clients' raw query samples, insertion times/throughput, percentiles and environment identity. The implementation runs driver then SDK in fixed order and records combined process CPU/RSS; it does not provide independent per-client peak memory. An unhandled fault aborts the run rather than recording a successful trial. Preserve failed-run context separately.

The optional index experiment is:

```sh
uv run python benchmarks/ann.py
```

To reproduce the separately measured tuned/held-out configuration:

```sh
uv run python benchmarks/ann.py --fetch-multiplier 3 --query-seed 43 --timeout 120 --output benchmarks/results/ann-heldout.json
```

It creates and removes an isolated generated-name table, compares a seeded 10,000-row/32-dimensional dataset over 20 queries, and writes `benchmarks/results/ann.json` when completed. Inspect its `EXPLAIN` output before interpreting indexed-query recall. Both benchmark scripts execute DDL against the configured database and must only target the isolated local prototype.

The [verification report](verification.md) records executed commands and result locations.

Its evidence retains both the original filtered-recall miss and the subsequent separate-query result. Increasing the fetch multiplier changes candidate retrieval and may affect latency; do not present the tuned result as the original default or extrapolate from this small experiment. The retained query plan still considers all candidate granules, so these runs do not establish a pruning/performance benefit.

No number in this protocol is a measured result. Raw evidence and summary interpretation must agree before documenting a speedup, latency target, memory bound, or recall result. A small synthetic sample is a prototype experiment, not a representative workload guarantee.
