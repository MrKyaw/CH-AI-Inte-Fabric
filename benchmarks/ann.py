"""Optional, explicit vector-index experiment against an exact SQL baseline."""

import argparse
import json
import time
from pathlib import Path
from uuid import uuid4

import numpy as np

from ai_fabric import FabricClient, FabricConfig


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-multiplier", type=float, default=1.0)
    parser.add_argument("--query-seed", type=int)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--output", type=Path, default=Path("benchmarks/results/ann.json"))
    args = parser.parse_args()
    if not 1 <= args.fetch_multiplier <= 1000:
        parser.error("fetch-multiplier must be between 1 and 1000")
    if not 1 <= args.timeout <= 300:
        parser.error("timeout must be between 1 and 300 seconds")
    config = FabricConfig.from_env().model_copy(update={"timeout": args.timeout})
    table = "ann_" + uuid4().hex
    rows, dimensions, k = 10000, 32, 10
    rng = np.random.default_rng(42)
    vectors = rng.normal(size=(rows, dimensions)).astype(np.float32)
    query_rng = rng if args.query_seed is None else np.random.default_rng(args.query_seed)
    queries = query_rng.normal(size=(20, dimensions)).astype(np.float32)
    report: dict[str, object] = {"seed": 42, "rows": rows, "dimensions": dimensions, "k": k}
    report["query_seed"] = args.query_seed
    report["fetch_multiplier"] = args.fetch_multiplier
    report["target_recall_at_10"] = 0.90
    with FabricClient(config) as client:
        report["server"] = client.query("SELECT version()").rows[0][0]
        client.command(
            f"CREATE TABLE {table} (id UInt64, embedding Array(Float32), category UInt8) "
            "ENGINE=MergeTree ORDER BY id"
        )
        try:
            client.insert_rows(
                table,
                ([i, v.tolist(), i % 2] for i, v in enumerate(vectors)),
                column_names=["id", "embedding", "category"],
            )
            sql = (
                f"SELECT id FROM {table} WHERE category = {{category:UInt8}} "  # noqa: S608 -- generated UUID table
                "ORDER BY cosineDistance(embedding, {q:Array(Float32)}) LIMIT 10"
            )
            exact = []
            exact_times = []
            for vector in queries:
                start = time.perf_counter()
                exact.append(
                    [
                        row[0]
                        for row in client.query(sql, {"q": vector.tolist(), "category": 0}).rows
                    ]
                )
                exact_times.append(time.perf_counter() - start)
            client.command("SET allow_experimental_vector_similarity_index = 1")
            client.command(
                f"ALTER TABLE {table} ADD INDEX vector_idx embedding "
                f"TYPE vector_similarity('hnsw', 'cosineDistance', {dimensions}) GRANULARITY 1"
            )
            client.command(
                f"ALTER TABLE {table} MATERIALIZE INDEX vector_idx SETTINGS mutations_sync=1"
            )
            indexed_sql = (
                sql + f" SETTINGS vector_search_index_fetch_multiplier={args.fetch_multiplier}"
            )
            measured, latencies = [], []
            for vector, target in zip(queries, exact, strict=True):
                start = time.perf_counter()
                actual = [
                    row[0]
                    for row in client.query(indexed_sql, {"q": vector.tolist(), "category": 0}).rows
                ]
                latencies.append(time.perf_counter() - start)
                measured.append(len(set(target) & set(actual)) / k)
            report.update(
                status="measured",
                recall_at_10=float(np.mean(measured)),
                target_met=bool(np.mean(measured) >= 0.90),
                per_query_recall=measured,
                exact_seconds=exact_times,
                indexed_seconds=latencies,
                explain=client.query(
                    "EXPLAIN indexes=1 " + indexed_sql, {"q": queries[0].tolist(), "category": 0}
                ).rows,
                caveat="Index existence alone does not prove index use; inspect EXPLAIN.",
            )
        finally:
            client.command(f"DROP TABLE {table}")
    path = args.output
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(path)


if __name__ == "__main__":
    main()
