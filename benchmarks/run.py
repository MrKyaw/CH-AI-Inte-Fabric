"""Reproducible SDK-versus-driver read/insert baseline; raw observations, no speed claims."""

import argparse
import json
import platform
import resource
import statistics
import time
from importlib.metadata import version
from pathlib import Path
from uuid import uuid4

import clickhouse_connect
import numpy as np

from ai_fabric import FabricClient, FabricConfig


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=10000)
    parser.add_argument("--repetitions", type=int, default=20)
    parser.add_argument("--output", type=Path, default=Path("benchmarks/results/local.json"))
    args = parser.parse_args()
    if args.rows < 1 or args.repetitions < 2:
        parser.error("rows >= 1 and repetitions >= 2 required")
    config = FabricConfig.from_env()
    driver = clickhouse_connect.get_client(
        host=config.host,
        port=config.port,
        username=config.username,
        password=config.password.get_secret_value(),
        database=config.database,
        secure=config.secure,
        autogenerate_session_id=False,
        query_retries=0,
    )
    table = "bench_" + uuid4().hex
    rng = np.random.default_rng(42)
    rows = list(enumerate(rng.normal(size=args.rows).tolist()))
    results: dict[str, object] = {
        "seed": 42,
        "rows": args.rows,
        "repetitions": args.repetitions,
        "warmup": 3,
        "concurrency": 1,
        "batch_size": config.batch_size,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "machine": platform.machine(),
        "driver": version("clickhouse-connect"),
        "server": driver.query("SELECT version()").result_rows[0][0],
    }
    with FabricClient(config) as client:
        client.command(
            f"CREATE TABLE {table} (id UInt64, value Float64) ENGINE=MergeTree ORDER BY id"
        )
        try:
            trials = {}
            for label in ("driver", "sdk"):
                started = time.perf_counter()
                if label == "sdk":
                    client.insert_rows(table, rows, column_names=["id", "value"])
                else:
                    for start in range(0, len(rows), config.batch_size):
                        driver.insert(
                            table,
                            rows[start : start + config.batch_size],
                            column_names=["id", "value"],
                        )
                elapsed = time.perf_counter() - started
                samples = []
                for iteration in range(args.repetitions + 3):
                    before = time.perf_counter()
                    sql = f"SELECT count(), sum(value) FROM {table}"  # noqa: S608 -- UUID table
                    if label == "sdk":
                        client.query(sql)
                    else:
                        driver.query(sql)
                    if iteration >= 3:
                        samples.append(time.perf_counter() - before)
                trials[label] = {
                    "insert_seconds": elapsed,
                    "rows_per_second": args.rows / elapsed,
                    "read_seconds": samples,
                    "p50": statistics.median(samples),
                    "p95": float(np.percentile(samples, 95)),
                    "p99": float(np.percentile(samples, 99)),
                    "errors": 0,
                }
                client.command(f"TRUNCATE TABLE {table}")
            results["trials"] = trials
            results["process_cpu_seconds"] = time.process_time()
            results["peak_rss_native"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            results["rss_unit"] = "bytes on macOS; KiB on Linux"
            results["limitation"] = (
                "single-process peak RSS/CPU includes both clients; fixed trial order"
            )
        finally:
            client.command(f"DROP TABLE {table}")
            driver.close()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    print(args.output)


if __name__ == "__main__":
    main()
