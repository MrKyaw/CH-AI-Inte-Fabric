# `benchmarks/ann.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `eadd2e42968e0fbcc2412900cfeb7773e37025df84502d6eeb26ee51e5f22f19` · 104 source lines.

[Source](../../../benchmarks/ann.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Optional, explicit vector-index experiment against an exact SQL baseline."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import argparse
```

Load dependencies: `argparse`. At module initialization.

### Line 4

```text
import json
```

Load dependencies: `json`. At module initialization.

### Line 5

```text
import time
```

Load dependencies: `time`. At module initialization.

### Line 6

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 7

```text
from uuid import uuid4
```

Import `uuid4` from `uuid`. At module initialization.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text
import numpy as np
```

Load dependencies: `numpy`. At module initialization.

### Line 10

```text

```

Separate logical steps without changing execution.

### Line 11

```text
from ai_fabric import FabricClient, FabricConfig
```

Import `FabricClient, FabricConfig` from `ai_fabric`. At module initialization.

### Line 12

```text

```

Separate logical steps without changing execution.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text
def main() -> None:
```

Define `main()` with return type `None`.

### Line 15

```text
    parser = argparse.ArgumentParser(description=__doc__)
```

Set `parser` from `argparse.ArgumentParser(description=__doc__)`. Within `main`.

### Line 16

```text
    parser.add_argument("--fetch-multiplier", type=float, default=1.0)
```

Evaluate `parser.add_argument("--fetch-multiplier", type=float, default=1.0)` for its documented operation or side effect. Within `main`.

### Line 17

```text
    parser.add_argument("--query-seed", type=int)
```

Evaluate `parser.add_argument("--query-seed", type=int)` for its documented operation or side effect. Within `main`.

### Line 18

```text
    parser.add_argument("--timeout", type=int, default=120)
```

Evaluate `parser.add_argument("--timeout", type=int, default=120)` for its documented operation or side effect. Within `main`.

### Line 19

```text
    parser.add_argument("--output", type=Path, default=Path("benchmarks/results/ann.json"))
```

Evaluate `parser.add_argument("--output", type=Path, default=Path("benchmarks/results/ann.json"))` for its documented operation or side effect. Within `main`.

### Line 20

```text
    args = parser.parse_args()
```

Set `args` from `parser.parse_args()`. Within `main`.

### Line 21

```text
    if not 1 <= args.fetch_multiplier <= 1000:
```

Select the branch using `not 1 <= args.fetch_multiplier <= 1000`. Within `main`.

### Line 22

```text
        parser.error("fetch-multiplier must be between 1 and 1000")
```

Evaluate `parser.error("fetch-multiplier must be between 1 and 1000")` for its documented operation or side effect. Within `main`.

### Line 23

```text
    if not 1 <= args.timeout <= 300:
```

Select the branch using `not 1 <= args.timeout <= 300`. Within `main`.

### Line 24

```text
        parser.error("timeout must be between 1 and 300 seconds")
```

Evaluate `parser.error("timeout must be between 1 and 300 seconds")` for its documented operation or side effect. Within `main`.

### Line 25

```text
    config = FabricConfig.from_env().model_copy(update={"timeout": args.timeout})
```

Set `config` from `FabricConfig.from_env().model_copy(update={"timeout": args.timeout})`. Within `main`.

### Line 26

```text
    table = "ann_" + uuid4().hex
```

Set `table` from `"ann_" + uuid4().hex`. Within `main`.

### Line 27

```text
    rows, dimensions, k = 10000, 32, 10
```

Set `rows, dimensions, k` from `10000, 32, 10`. Within `main`.

### Line 28

```text
    rng = np.random.default_rng(42)
```

Set `rng` from `np.random.default_rng(42)`. Within `main`.

### Line 29

```text
    vectors = rng.normal(size=(rows, dimensions)).astype(np.float32)
```

Set `vectors` from `rng.normal(size=(rows, dimensions)).astype(np.float32)`. Within `main`.

### Line 30

```text
    query_rng = rng if args.query_seed is None else np.random.default_rng(args.query_seed)
```

Set `query_rng` from `rng if args.query_seed is None else np.random.default_rng(args.query_seed)`. Within `main`.

### Line 31

```text
    queries = query_rng.normal(size=(20, dimensions)).astype(np.float32)
```

Set `queries` from `query_rng.normal(size=(20, dimensions)).astype(np.float32)`. Within `main`.

### Line 32

```text
    report: dict[str, object] = {"seed": 42, "rows": rows, "dimensions": dimensions, "k": k}
```

Declare `report` as `dict&#91;str, object&#93;` with `{"seed": 42, "rows": rows, "dimensions": dimensions, "k": k}`. Within `main`.

### Line 33

```text
    report["query_seed"] = args.query_seed
```

Set `report&#91;"query_seed"&#93;` from `args.query_seed`. Within `main`.

### Line 34

```text
    report["fetch_multiplier"] = args.fetch_multiplier
```

Set `report&#91;"fetch_multiplier"&#93;` from `args.fetch_multiplier`. Within `main`.

### Line 35

```text
    report["target_recall_at_10"] = 0.90
```

Set `report&#91;"target_recall_at_10"&#93;` from `0.90`. Within `main`.

### Line 36

```text
    with FabricClient(config) as client:
```

Enter resource context `FabricClient(config)` and run its cleanup on exit. Within `main`.

### Line 37

```text
        report["server"] = client.query("SELECT version()").rows[0][0]
```

Set `report&#91;"server"&#93;` from `client.query("SELECT version()").rows&#91;0&#93;&#91;0&#93;`. Within `main`.

### Line 38

```text
        client.command(
```

Evaluate `client.command(             f"CREATE TABLE {table} (id UInt64, embedding Array(Float32), category UInt8) "             "ENGINE=MergeTree ORDER BY id"         )` for its documented operation or side effect. Within `main`.

### Line 39

```text
            f"CREATE TABLE {table} (id UInt64, embedding Array(Float32), category UInt8) "
```

Evaluate `client.command(             f"CREATE TABLE {table} (id UInt64, embedding Array(Float32), category UInt8) "             "ENGINE=MergeTree ORDER BY id"         )` for its documented operation or side effect. Within `main`.

### Line 40

```text
            "ENGINE=MergeTree ORDER BY id"
```

Evaluate `client.command(             f"CREATE TABLE {table} (id UInt64, embedding Array(Float32), category UInt8) "             "ENGINE=MergeTree ORDER BY id"         )` for its documented operation or side effect. Within `main`.

### Line 41

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 42

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `main`.

### Line 43

```text
            client.insert_rows(
```

Evaluate `client.insert_rows(                 table,                 (&#91;i, v.tolist(), i % 2&#93; for i, v in enumerate(vectors)),                 column_names=&#91;"id", "embedding", "category"&#93;,             )` for its documented operation or side effect. Within `main`.

### Line 44

```text
                table,
```

Evaluate `client.insert_rows(                 table,                 (&#91;i, v.tolist(), i % 2&#93; for i, v in enumerate(vectors)),                 column_names=&#91;"id", "embedding", "category"&#93;,             )` for its documented operation or side effect. Within `main`.

### Line 45

```text
                ([i, v.tolist(), i % 2] for i, v in enumerate(vectors)),
```

Evaluate `client.insert_rows(                 table,                 (&#91;i, v.tolist(), i % 2&#93; for i, v in enumerate(vectors)),                 column_names=&#91;"id", "embedding", "category"&#93;,             )` for its documented operation or side effect. Within `main`.

### Line 46

```text
                column_names=["id", "embedding", "category"],
```

Evaluate `client.insert_rows(                 table,                 (&#91;i, v.tolist(), i % 2&#93; for i, v in enumerate(vectors)),                 column_names=&#91;"id", "embedding", "category"&#93;,             )` for its documented operation or side effect. Within `main`.

### Line 47

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 48

```text
            sql = (
```

Set `sql` from `f"SELECT id FROM {table} WHERE category = {{category:UInt8}} "  # noqa: S608 -- generated UUID table                 "ORDER BY cosineDistance(embedding, {q:Array(Float32)}) LIMIT 10"`. Within `main`.

### Line 49

```text
                f"SELECT id FROM {table} WHERE category = {{category:UInt8}} "  # noqa: S608 -- generated UUID table
```

Set `sql` from `f"SELECT id FROM {table} WHERE category = {{category:UInt8}} "  # noqa: S608 -- generated UUID table                 "ORDER BY cosineDistance(embedding, {q:Array(Float32)}) LIMIT 10"`. Within `main`.

### Line 50

```text
                "ORDER BY cosineDistance(embedding, {q:Array(Float32)}) LIMIT 10"
```

Set `sql` from `f"SELECT id FROM {table} WHERE category = {{category:UInt8}} "  # noqa: S608 -- generated UUID table                 "ORDER BY cosineDistance(embedding, {q:Array(Float32)}) LIMIT 10"`. Within `main`.

### Line 51

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 52

```text
            exact = []
```

Set `exact` from `&#91;&#93;`. Within `main`.

### Line 53

```text
            exact_times = []
```

Set `exact_times` from `&#91;&#93;`. Within `main`.

### Line 54

```text
            for vector in queries:
```

Process each `vector` from `queries`. Within `main`.

### Line 55

```text
                start = time.perf_counter()
```

Set `start` from `time.perf_counter()`. Within `main`.

### Line 56

```text
                exact.append(
```

Evaluate `exact.append(                     &#91;                         row&#91;0&#93;                         for row in client.query(sql, {"q": vector.tolist(), "category": 0}).rows                     &#93;                 )` for its documented operation or side effect. Within `main`.

### Line 57

```text
                    [
```

Evaluate `exact.append(                     &#91;                         row&#91;0&#93;                         for row in client.query(sql, {"q": vector.tolist(), "category": 0}).rows                     &#93;                 )` for its documented operation or side effect. Within `main`.

### Line 58

```text
                        row[0]
```

Evaluate `exact.append(                     &#91;                         row&#91;0&#93;                         for row in client.query(sql, {"q": vector.tolist(), "category": 0}).rows                     &#93;                 )` for its documented operation or side effect. Within `main`.

### Line 59

```text
                        for row in client.query(sql, {"q": vector.tolist(), "category": 0}).rows
```

Evaluate `exact.append(                     &#91;                         row&#91;0&#93;                         for row in client.query(sql, {"q": vector.tolist(), "category": 0}).rows                     &#93;                 )` for its documented operation or side effect. Within `main`.

### Line 60

```text
                    ]
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 61

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 62

```text
                exact_times.append(time.perf_counter() - start)
```

Evaluate `exact_times.append(time.perf_counter() - start)` for its documented operation or side effect. Within `main`.

### Line 63

```text
            client.command("SET allow_experimental_vector_similarity_index = 1")
```

Evaluate `client.command("SET allow_experimental_vector_similarity_index = 1")` for its documented operation or side effect. Within `main`.

### Line 64

```text
            client.command(
```

Evaluate `client.command(                 f"ALTER TABLE {table} ADD INDEX vector_idx embedding "                 f"TYPE vector_similarity('hnsw', 'cosineDistance', {dimensions}) GRANULARITY 1"             )` for its documented operation or side effect. Within `main`.

### Line 65

```text
                f"ALTER TABLE {table} ADD INDEX vector_idx embedding "
```

Evaluate `client.command(                 f"ALTER TABLE {table} ADD INDEX vector_idx embedding "                 f"TYPE vector_similarity('hnsw', 'cosineDistance', {dimensions}) GRANULARITY 1"             )` for its documented operation or side effect. Within `main`.

### Line 66

```text
                f"TYPE vector_similarity('hnsw', 'cosineDistance', {dimensions}) GRANULARITY 1"
```

Evaluate `client.command(                 f"ALTER TABLE {table} ADD INDEX vector_idx embedding "                 f"TYPE vector_similarity('hnsw', 'cosineDistance', {dimensions}) GRANULARITY 1"             )` for its documented operation or side effect. Within `main`.

### Line 67

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 68

```text
            client.command(
```

Evaluate `client.command(                 f"ALTER TABLE {table} MATERIALIZE INDEX vector_idx SETTINGS mutations_sync=1"             )` for its documented operation or side effect. Within `main`.

### Line 69

```text
                f"ALTER TABLE {table} MATERIALIZE INDEX vector_idx SETTINGS mutations_sync=1"
```

Evaluate `client.command(                 f"ALTER TABLE {table} MATERIALIZE INDEX vector_idx SETTINGS mutations_sync=1"             )` for its documented operation or side effect. Within `main`.

### Line 70

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 71

```text
            indexed_sql = (
```

Set `indexed_sql` from `sql + f" SETTINGS vector_search_index_fetch_multiplier={args.fetch_multiplier}"`. Within `main`.

### Line 72

```text
                sql + f" SETTINGS vector_search_index_fetch_multiplier={args.fetch_multiplier}"
```

Set `indexed_sql` from `sql + f" SETTINGS vector_search_index_fetch_multiplier={args.fetch_multiplier}"`. Within `main`.

### Line 73

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 74

```text
            measured, latencies = [], []
```

Set `measured, latencies` from `&#91;&#93;, &#91;&#93;`. Within `main`.

### Line 75

```text
            for vector, target in zip(queries, exact, strict=True):
```

Process each `vector, target` from `zip(queries, exact, strict=True)`. Within `main`.

### Line 76

```text
                start = time.perf_counter()
```

Set `start` from `time.perf_counter()`. Within `main`.

### Line 77

```text
                actual = [
```

Set `actual` from `&#91;                     row&#91;0&#93;                     for row in client.query(indexed_sql, {"q": vector.tolist(), "category": 0}).rows                 &#93;`. Within `main`.

### Line 78

```text
                    row[0]
```

Set `actual` from `&#91;                     row&#91;0&#93;                     for row in client.query(indexed_sql, {"q": vector.tolist(), "category": 0}).rows                 &#93;`. Within `main`.

### Line 79

```text
                    for row in client.query(indexed_sql, {"q": vector.tolist(), "category": 0}).rows
```

Set `actual` from `&#91;                     row&#91;0&#93;                     for row in client.query(indexed_sql, {"q": vector.tolist(), "category": 0}).rows                 &#93;`. Within `main`.

### Line 80

```text
                ]
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 81

```text
                latencies.append(time.perf_counter() - start)
```

Evaluate `latencies.append(time.perf_counter() - start)` for its documented operation or side effect. Within `main`.

### Line 82

```text
                measured.append(len(set(target) & set(actual)) / k)
```

Evaluate `measured.append(len(set(target) & set(actual)) / k)` for its documented operation or side effect. Within `main`.

### Line 83

```text
            report.update(
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 84

```text
                status="measured",
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 85

```text
                recall_at_10=float(np.mean(measured)),
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 86

```text
                target_met=bool(np.mean(measured) >= 0.90),
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 87

```text
                per_query_recall=measured,
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 88

```text
                exact_seconds=exact_times,
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 89

```text
                indexed_seconds=latencies,
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 90

```text
                explain=client.query(
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 91

```text
                    "EXPLAIN indexes=1 " + indexed_sql, {"q": queries[0].tolist(), "category": 0}
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 92

```text
                ).rows,
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 93

```text
                caveat="Index existence alone does not prove index use; inspect EXPLAIN.",
```

Evaluate `report.update(                 status="measured",                 recall_at_10=float(np.mean(measured)),                 target_met=bool(np.mean(measured) >= 0.90),                 per_query_recall=measured,                 exact_seconds=exact_times,                 indexed_seconds=latencies,                 explain=client.query(                     "EXPLAIN indexes=1 " + indexed_sql, {"q": queries&#91;0&#93;.tolist(), "category": 0}                 ).rows,                 caveat="Index existence alone does not prove index use; inspect EXPLAIN.",             )` for its documented operation or side effect. Within `main`.

### Line 94

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 95

```text
        finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `main`.

### Line 96

```text
            client.command(f"DROP TABLE {table}")
```

Evaluate `client.command(f"DROP TABLE {table}")` for its documented operation or side effect. Within `main`.

### Line 97

```text
    path = args.output
```

Set `path` from `args.output`. Within `main`.

### Line 98

```text
    path.parent.mkdir(parents=True, exist_ok=True)
```

Evaluate `path.parent.mkdir(parents=True, exist_ok=True)` for its documented operation or side effect. Within `main`.

### Line 99

```text
    path.write_text(json.dumps(report, indent=2) + "\n")
```

Evaluate `path.write_text(json.dumps(report, indent=2) + "\n")` for its documented operation or side effect. Within `main`.

### Line 100

```text
    print(path)
```

Evaluate `print(path)` for its documented operation or side effect. Within `main`.

### Line 101

```text

```

Separate logical steps without changing execution.

### Line 102

```text

```

Separate logical steps without changing execution.

### Line 103

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 104

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. At module initialization.
