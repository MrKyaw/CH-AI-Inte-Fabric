# `benchmarks/run.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `667f2508319f591fec2772ebabdde8a4245b1f3e34d8a14ef9790d4685f6b2ec` · 108 source lines.

[Source](../../../benchmarks/run.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Reproducible SDK-versus-driver read/insert baseline; raw observations, no speed claims."""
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
import platform
```

Load dependencies: `platform`. At module initialization.

### Line 6

```text
import resource
```

Load dependencies: `resource`. At module initialization.

### Line 7

```text
import statistics
```

Load dependencies: `statistics`. At module initialization.

### Line 8

```text
import time
```

Load dependencies: `time`. At module initialization.

### Line 9

```text
from importlib.metadata import version
```

Import `version` from `importlib.metadata`. At module initialization.

### Line 10

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 11

```text
from uuid import uuid4
```

Import `uuid4` from `uuid`. At module initialization.

### Line 12

```text

```

Separate logical steps without changing execution.

### Line 13

```text
import clickhouse_connect
```

Load dependencies: `clickhouse_connect`. At module initialization.

### Line 14

```text
import numpy as np
```

Load dependencies: `numpy`. At module initialization.

### Line 15

```text

```

Separate logical steps without changing execution.

### Line 16

```text
from ai_fabric import FabricClient, FabricConfig
```

Import `FabricClient, FabricConfig` from `ai_fabric`. At module initialization.

### Line 17

```text

```

Separate logical steps without changing execution.

### Line 18

```text

```

Separate logical steps without changing execution.

### Line 19

```text
def main() -> None:
```

Define `main()` with return type `None`.

### Line 20

```text
    parser = argparse.ArgumentParser()
```

Set `parser` from `argparse.ArgumentParser()`. Within `main`.

### Line 21

```text
    parser.add_argument("--rows", type=int, default=10000)
```

Evaluate `parser.add_argument("--rows", type=int, default=10000)` for its documented operation or side effect. Within `main`.

### Line 22

```text
    parser.add_argument("--repetitions", type=int, default=20)
```

Evaluate `parser.add_argument("--repetitions", type=int, default=20)` for its documented operation or side effect. Within `main`.

### Line 23

```text
    parser.add_argument("--output", type=Path, default=Path("benchmarks/results/local.json"))
```

Evaluate `parser.add_argument("--output", type=Path, default=Path("benchmarks/results/local.json"))` for its documented operation or side effect. Within `main`.

### Line 24

```text
    args = parser.parse_args()
```

Set `args` from `parser.parse_args()`. Within `main`.

### Line 25

```text
    if args.rows < 1 or args.repetitions < 2:
```

Select the branch using `args.rows < 1 or args.repetitions < 2`. Within `main`.

### Line 26

```text
        parser.error("rows >= 1 and repetitions >= 2 required")
```

Evaluate `parser.error("rows >= 1 and repetitions >= 2 required")` for its documented operation or side effect. Within `main`.

### Line 27

```text
    config = FabricConfig.from_env()
```

Set `config` from `FabricConfig.from_env()`. Within `main`.

### Line 28

```text
    driver = clickhouse_connect.get_client(
```

Set `driver` from `clickhouse_connect.get_client(         host=config.host,         port=config.port,         username=config.username,         password=config.password.get_secret_value(),         database=config.database,         secure=config.secure,         autogenerate_session_id=False,         query_retries=0,     )`. Within `main`.

### Line 29

```text
        host=config.host,
```

Set `driver` from `clickhouse_connect.get_client(         host=config.host,         port=config.port,         username=config.username,         password=config.password.get_secret_value(),         database=config.database,         secure=config.secure,         autogenerate_session_id=False,         query_retries=0,     )`. Within `main`.

### Line 30

```text
        port=config.port,
```

Set `driver` from `clickhouse_connect.get_client(         host=config.host,         port=config.port,         username=config.username,         password=config.password.get_secret_value(),         database=config.database,         secure=config.secure,         autogenerate_session_id=False,         query_retries=0,     )`. Within `main`.

### Line 31

```text
        username=config.username,
```

Set `driver` from `clickhouse_connect.get_client(         host=config.host,         port=config.port,         username=config.username,         password=config.password.get_secret_value(),         database=config.database,         secure=config.secure,         autogenerate_session_id=False,         query_retries=0,     )`. Within `main`.

### Line 32

```text
        password=config.password.get_secret_value(),
```

Set `driver` from `clickhouse_connect.get_client(         host=config.host,         port=config.port,         username=config.username,         password=config.password.get_secret_value(),         database=config.database,         secure=config.secure,         autogenerate_session_id=False,         query_retries=0,     )`. Within `main`.

### Line 33

```text
        database=config.database,
```

Set `driver` from `clickhouse_connect.get_client(         host=config.host,         port=config.port,         username=config.username,         password=config.password.get_secret_value(),         database=config.database,         secure=config.secure,         autogenerate_session_id=False,         query_retries=0,     )`. Within `main`.

### Line 34

```text
        secure=config.secure,
```

Set `driver` from `clickhouse_connect.get_client(         host=config.host,         port=config.port,         username=config.username,         password=config.password.get_secret_value(),         database=config.database,         secure=config.secure,         autogenerate_session_id=False,         query_retries=0,     )`. Within `main`.

### Line 35

```text
        autogenerate_session_id=False,
```

Set `driver` from `clickhouse_connect.get_client(         host=config.host,         port=config.port,         username=config.username,         password=config.password.get_secret_value(),         database=config.database,         secure=config.secure,         autogenerate_session_id=False,         query_retries=0,     )`. Within `main`.

### Line 36

```text
        query_retries=0,
```

Set `driver` from `clickhouse_connect.get_client(         host=config.host,         port=config.port,         username=config.username,         password=config.password.get_secret_value(),         database=config.database,         secure=config.secure,         autogenerate_session_id=False,         query_retries=0,     )`. Within `main`.

### Line 37

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 38

```text
    table = "bench_" + uuid4().hex
```

Set `table` from `"bench_" + uuid4().hex`. Within `main`.

### Line 39

```text
    rng = np.random.default_rng(42)
```

Set `rng` from `np.random.default_rng(42)`. Within `main`.

### Line 40

```text
    rows = list(enumerate(rng.normal(size=args.rows).tolist()))
```

Set `rows` from `list(enumerate(rng.normal(size=args.rows).tolist()))`. Within `main`.

### Line 41

```text
    results: dict[str, object] = {
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 42

```text
        "seed": 42,
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 43

```text
        "rows": args.rows,
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 44

```text
        "repetitions": args.repetitions,
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 45

```text
        "warmup": 3,
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 46

```text
        "concurrency": 1,
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 47

```text
        "batch_size": config.batch_size,
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 48

```text
        "python": platform.python_version(),
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 49

```text
        "platform": platform.platform(),
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 50

```text
        "machine": platform.machine(),
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 51

```text
        "driver": version("clickhouse-connect"),
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 52

```text
        "server": driver.query("SELECT version()").result_rows[0][0],
```

Declare `results` as `dict&#91;str, object&#93;` with `{         "seed": 42,         "rows": args.rows,         "repetitions": args.repetitions,         "warmup": 3,         "concurrency": 1,         "batch_size": config.batch_size,         "python": platform.python_version(),         "platform": platform.platform(),         "machine": platform.machine(),         "driver": version("clickhouse-connect"),         "server": driver.query("SELECT version()").result_rows&#91;0&#93;&#91;0&#93;,     }`. Within `main`.

### Line 53

```text
    }
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 54

```text
    with FabricClient(config) as client:
```

Enter resource context `FabricClient(config)` and run its cleanup on exit. Within `main`.

### Line 55

```text
        client.command(
```

Evaluate `client.command(             f"CREATE TABLE {table} (id UInt64, value Float64) ENGINE=MergeTree ORDER BY id"         )` for its documented operation or side effect. Within `main`.

### Line 56

```text
            f"CREATE TABLE {table} (id UInt64, value Float64) ENGINE=MergeTree ORDER BY id"
```

Evaluate `client.command(             f"CREATE TABLE {table} (id UInt64, value Float64) ENGINE=MergeTree ORDER BY id"         )` for its documented operation or side effect. Within `main`.

### Line 57

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 58

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `main`.

### Line 59

```text
            trials = {}
```

Set `trials` from `{}`. Within `main`.

### Line 60

```text
            for label in ("driver", "sdk"):
```

Process each `label` from `("driver", "sdk")`. Within `main`.

### Line 61

```text
                started = time.perf_counter()
```

Set `started` from `time.perf_counter()`. Within `main`.

### Line 62

```text
                if label == "sdk":
```

Select the branch using `label == "sdk"`. Within `main`.

### Line 63

```text
                    client.insert_rows(table, rows, column_names=["id", "value"])
```

Evaluate `client.insert_rows(table, rows, column_names=&#91;"id", "value"&#93;)` for its documented operation or side effect. Within `main`.

### Line 64

```text
                else:
```

Select the branch using `label == "sdk"`. Within `main`.

### Line 65

```text
                    for start in range(0, len(rows), config.batch_size):
```

Process each `start` from `range(0, len(rows), config.batch_size)`. Within `main`.

### Line 66

```text
                        driver.insert(
```

Evaluate `driver.insert(                             table,                             rows&#91;start : start + config.batch_size&#93;,                             column_names=&#91;"id", "value"&#93;,                         )` for its documented operation or side effect. Within `main`.

### Line 67

```text
                            table,
```

Evaluate `driver.insert(                             table,                             rows&#91;start : start + config.batch_size&#93;,                             column_names=&#91;"id", "value"&#93;,                         )` for its documented operation or side effect. Within `main`.

### Line 68

```text
                            rows[start : start + config.batch_size],
```

Evaluate `driver.insert(                             table,                             rows&#91;start : start + config.batch_size&#93;,                             column_names=&#91;"id", "value"&#93;,                         )` for its documented operation or side effect. Within `main`.

### Line 69

```text
                            column_names=["id", "value"],
```

Evaluate `driver.insert(                             table,                             rows&#91;start : start + config.batch_size&#93;,                             column_names=&#91;"id", "value"&#93;,                         )` for its documented operation or side effect. Within `main`.

### Line 70

```text
                        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 71

```text
                elapsed = time.perf_counter() - started
```

Set `elapsed` from `time.perf_counter() - started`. Within `main`.

### Line 72

```text
                samples = []
```

Set `samples` from `&#91;&#93;`. Within `main`.

### Line 73

```text
                for iteration in range(args.repetitions + 3):
```

Process each `iteration` from `range(args.repetitions + 3)`. Within `main`.

### Line 74

```text
                    before = time.perf_counter()
```

Set `before` from `time.perf_counter()`. Within `main`.

### Line 75

```text
                    sql = f"SELECT count(), sum(value) FROM {table}"  # noqa: S608 -- UUID table
```

Set `sql` from `f"SELECT count(), sum(value) FROM {table}"`. Within `main`.

### Line 76

```text
                    if label == "sdk":
```

Select the branch using `label == "sdk"`. Within `main`.

### Line 77

```text
                        client.query(sql)
```

Evaluate `client.query(sql)` for its documented operation or side effect. Within `main`.

### Line 78

```text
                    else:
```

Select the branch using `label == "sdk"`. Within `main`.

### Line 79

```text
                        driver.query(sql)
```

Evaluate `driver.query(sql)` for its documented operation or side effect. Within `main`.

### Line 80

```text
                    if iteration >= 3:
```

Select the branch using `iteration >= 3`. Within `main`.

### Line 81

```text
                        samples.append(time.perf_counter() - before)
```

Evaluate `samples.append(time.perf_counter() - before)` for its documented operation or side effect. Within `main`.

### Line 82

```text
                trials[label] = {
```

Set `trials&#91;label&#93;` from `{                     "insert_seconds": elapsed,                     "rows_per_second": args.rows / elapsed,                     "read_seconds": samples,                     "p50": statistics.median(samples),                     "p95": float(np.percentile(samples, 95)),                     "p99": float(np.percentile(samples, 99)),                     "errors": 0,                 }`. Within `main`.

### Line 83

```text
                    "insert_seconds": elapsed,
```

Set `trials&#91;label&#93;` from `{                     "insert_seconds": elapsed,                     "rows_per_second": args.rows / elapsed,                     "read_seconds": samples,                     "p50": statistics.median(samples),                     "p95": float(np.percentile(samples, 95)),                     "p99": float(np.percentile(samples, 99)),                     "errors": 0,                 }`. Within `main`.

### Line 84

```text
                    "rows_per_second": args.rows / elapsed,
```

Set `trials&#91;label&#93;` from `{                     "insert_seconds": elapsed,                     "rows_per_second": args.rows / elapsed,                     "read_seconds": samples,                     "p50": statistics.median(samples),                     "p95": float(np.percentile(samples, 95)),                     "p99": float(np.percentile(samples, 99)),                     "errors": 0,                 }`. Within `main`.

### Line 85

```text
                    "read_seconds": samples,
```

Set `trials&#91;label&#93;` from `{                     "insert_seconds": elapsed,                     "rows_per_second": args.rows / elapsed,                     "read_seconds": samples,                     "p50": statistics.median(samples),                     "p95": float(np.percentile(samples, 95)),                     "p99": float(np.percentile(samples, 99)),                     "errors": 0,                 }`. Within `main`.

### Line 86

```text
                    "p50": statistics.median(samples),
```

Set `trials&#91;label&#93;` from `{                     "insert_seconds": elapsed,                     "rows_per_second": args.rows / elapsed,                     "read_seconds": samples,                     "p50": statistics.median(samples),                     "p95": float(np.percentile(samples, 95)),                     "p99": float(np.percentile(samples, 99)),                     "errors": 0,                 }`. Within `main`.

### Line 87

```text
                    "p95": float(np.percentile(samples, 95)),
```

Set `trials&#91;label&#93;` from `{                     "insert_seconds": elapsed,                     "rows_per_second": args.rows / elapsed,                     "read_seconds": samples,                     "p50": statistics.median(samples),                     "p95": float(np.percentile(samples, 95)),                     "p99": float(np.percentile(samples, 99)),                     "errors": 0,                 }`. Within `main`.

### Line 88

```text
                    "p99": float(np.percentile(samples, 99)),
```

Set `trials&#91;label&#93;` from `{                     "insert_seconds": elapsed,                     "rows_per_second": args.rows / elapsed,                     "read_seconds": samples,                     "p50": statistics.median(samples),                     "p95": float(np.percentile(samples, 95)),                     "p99": float(np.percentile(samples, 99)),                     "errors": 0,                 }`. Within `main`.

### Line 89

```text
                    "errors": 0,
```

Set `trials&#91;label&#93;` from `{                     "insert_seconds": elapsed,                     "rows_per_second": args.rows / elapsed,                     "read_seconds": samples,                     "p50": statistics.median(samples),                     "p95": float(np.percentile(samples, 95)),                     "p99": float(np.percentile(samples, 99)),                     "errors": 0,                 }`. Within `main`.

### Line 90

```text
                }
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 91

```text
                client.command(f"TRUNCATE TABLE {table}")
```

Evaluate `client.command(f"TRUNCATE TABLE {table}")` for its documented operation or side effect. Within `main`.

### Line 92

```text
            results["trials"] = trials
```

Set `results&#91;"trials"&#93;` from `trials`. Within `main`.

### Line 93

```text
            results["process_cpu_seconds"] = time.process_time()
```

Set `results&#91;"process_cpu_seconds"&#93;` from `time.process_time()`. Within `main`.

### Line 94

```text
            results["peak_rss_native"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
```

Set `results&#91;"peak_rss_native"&#93;` from `resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`. Within `main`.

### Line 95

```text
            results["rss_unit"] = "bytes on macOS; KiB on Linux"
```

Set `results&#91;"rss_unit"&#93;` from `"bytes on macOS; KiB on Linux"`. Within `main`.

### Line 96

```text
            results["limitation"] = (
```

Set `results&#91;"limitation"&#93;` from `"single-process peak RSS/CPU includes both clients; fixed trial order"`. Within `main`.

### Line 97

```text
                "single-process peak RSS/CPU includes both clients; fixed trial order"
```

Set `results&#91;"limitation"&#93;` from `"single-process peak RSS/CPU includes both clients; fixed trial order"`. Within `main`.

### Line 98

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 99

```text
        finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `main`.

### Line 100

```text
            client.command(f"DROP TABLE {table}")
```

Evaluate `client.command(f"DROP TABLE {table}")` for its documented operation or side effect. Within `main`.

### Line 101

```text
            driver.close()
```

Evaluate `driver.close()` for its documented operation or side effect. Within `main`.

### Line 102

```text
    args.output.parent.mkdir(parents=True, exist_ok=True)
```

Evaluate `args.output.parent.mkdir(parents=True, exist_ok=True)` for its documented operation or side effect. Within `main`.

### Line 103

```text
    args.output.write_text(json.dumps(results, indent=2) + "\n")
```

Evaluate `args.output.write_text(json.dumps(results, indent=2) + "\n")` for its documented operation or side effect. Within `main`.

### Line 104

```text
    print(args.output)
```

Evaluate `print(args.output)` for its documented operation or side effect. Within `main`.

### Line 105

```text

```

Separate logical steps without changing execution.

### Line 106

```text

```

Separate logical steps without changing execution.

### Line 107

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 108

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. At module initialization.
