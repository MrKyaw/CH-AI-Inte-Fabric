# `src/ai_fabric/cli.py`

Generated; edit the source or generator, then regenerate.

Purpose: explicit command-line workflows.

SHA-256: `2ed8d0d3f78a5cc70a77db3696c2a6da7651f6125c3d15ee88c23ae9d11356bf` · 86 source lines.

[Source](../../../../src/ai_fabric/cli.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Scriptable local workflows; JSON output keeps examples composable."""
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
import os
```

Load dependencies: `os`. At module initialization.

### Line 6

```text
import sys
```

Load dependencies: `sys`. At module initialization.

### Line 7

```text
from datetime import datetime
```

Import `datetime` from `datetime`. At module initialization.

### Line 8

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 9

```text
from typing import Any
```

Import `Any` from `typing`. At module initialization.

### Line 10

```text

```

Separate logical steps without changing execution.

### Line 11

```text
from ai_fabric import Document, FabricClient, FabricConfig, FabricError, FeatureEvent
```

Import `Document, FabricClient, FabricConfig, FabricError, FeatureEvent` from `ai_fabric`. At module initialization.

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
    parser = argparse.ArgumentParser(prog="fabric", description="AI Integration Fabric")
```

Set `parser` from `argparse.ArgumentParser(prog="fabric", description="AI Integration Fabric")`. Within `main`.

### Line 16

```text
    sub = parser.add_subparsers(dest="command", required=True)
```

Set `sub` from `parser.add_subparsers(dest="command", required=True)`. Within `main`.

### Line 17

```text
    sub.add_parser("init", help="initialize schema with administrative credentials")
```

Evaluate `sub.add_parser("init", help="initialize schema with administrative credentials")` for its documented operation or side effect. Within `main`.

### Line 18

```text
    for command in ("ingest", "features-load"):
```

Process each `command` from `("ingest", "features-load")`. Within `main`.

### Line 19

```text
        sub.add_parser(command).add_argument("file", type=Path)
```

Evaluate `sub.add_parser(command).add_argument("file", type=Path)` for its documented operation or side effect. Within `main`.

### Line 20

```text
    for command in ("search", "rag"):
```

Process each `command` from `("search", "rag")`. Within `main`.

### Line 21

```text
        option = sub.add_parser(command)
```

Set `option` from `sub.add_parser(command)`. Within `main`.

### Line 22

```text
        option.add_argument("--vector", required=True, type=json.loads)
```

Evaluate `option.add_argument("--vector", required=True, type=json.loads)` for its documented operation or side effect. Within `main`.

### Line 23

```text
        option.add_argument("--k", default=5, type=int)
```

Evaluate `option.add_argument("--k", default=5, type=int)` for its documented operation or side effect. Within `main`.

### Line 24

```text
    option = sub.add_parser("features-as-of")
```

Set `option` from `sub.add_parser("features-as-of")`. Within `main`.

### Line 25

```text
    option.add_argument("--entity", required=True)
```

Evaluate `option.add_argument("--entity", required=True)` for its documented operation or side effect. Within `main`.

### Line 26

```text
    option.add_argument("--at", required=True, type=datetime.fromisoformat)
```

Evaluate `option.add_argument("--at", required=True, type=datetime.fromisoformat)` for its documented operation or side effect. Within `main`.

### Line 27

```text
    option.add_argument("--names", required=True, nargs="+")
```

Evaluate `option.add_argument("--names", required=True, nargs="+")` for its documented operation or side effect. Within `main`.

### Line 28

```text
    option = sub.add_parser("serve")
```

Set `option` from `sub.add_parser("serve")`. Within `main`.

### Line 29

```text
    option.add_argument("--port", type=int, default=18080)
```

Evaluate `option.add_argument("--port", type=int, default=18080)` for its documented operation or side effect. Within `main`.

### Line 30

```text
    option.add_argument("--host", default="127.0.0.1")
```

Evaluate `option.add_argument("--host", default="127.0.0.1")` for its documented operation or side effect. Within `main`.

### Line 31

```text
    args = parser.parse_args()
```

Set `args` from `parser.parse_args()`. Within `main`.

### Line 32

```text
    if endpoint := os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT"):
```

Select the branch using `endpoint := os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT")`. Within `main`.

### Line 33

```text
        from ai_fabric.telemetry import configure_telemetry
```

Import `configure_telemetry` from `ai_fabric.telemetry`. Within `main`.

### Line 34

```text

```

Separate logical steps without changing execution.

### Line 35

```text
        configure_telemetry(endpoint)
```

Evaluate `configure_telemetry(endpoint)` for its documented operation or side effect. Within `main`.

### Line 36

```text
    try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `main`.

### Line 37

```text
        if args.command == "serve":
```

Select the branch using `args.command == "serve"`. Within `main`.

### Line 38

```text
            import uvicorn
```

Load dependencies: `uvicorn`. Within `main`.

### Line 39

```text

```

Separate logical steps without changing execution.

### Line 40

```text
            from ai_fabric.api import create_app
```

Import `create_app` from `ai_fabric.api`. Within `main`.

### Line 41

```text

```

Separate logical steps without changing execution.

### Line 42

```text
            config = FabricConfig.from_env()
```

Set `config` from `FabricConfig.from_env()`. Within `main`.

### Line 43

```text
            uvicorn.run(
```

Evaluate `uvicorn.run(                 create_app(config),                 host=args.host,                 port=args.port,                 limit_concurrency=config.max_concurrency + config.queue_capacity,             )` for its documented operation or side effect. Within `main`.

### Line 44

```text
                create_app(config),
```

Evaluate `uvicorn.run(                 create_app(config),                 host=args.host,                 port=args.port,                 limit_concurrency=config.max_concurrency + config.queue_capacity,             )` for its documented operation or side effect. Within `main`.

### Line 45

```text
                host=args.host,
```

Evaluate `uvicorn.run(                 create_app(config),                 host=args.host,                 port=args.port,                 limit_concurrency=config.max_concurrency + config.queue_capacity,             )` for its documented operation or side effect. Within `main`.

### Line 46

```text
                port=args.port,
```

Evaluate `uvicorn.run(                 create_app(config),                 host=args.host,                 port=args.port,                 limit_concurrency=config.max_concurrency + config.queue_capacity,             )` for its documented operation or side effect. Within `main`.

### Line 47

```text
                limit_concurrency=config.max_concurrency + config.queue_capacity,
```

Evaluate `uvicorn.run(                 create_app(config),                 host=args.host,                 port=args.port,                 limit_concurrency=config.max_concurrency + config.queue_capacity,             )` for its documented operation or side effect. Within `main`.

### Line 48

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 49

```text
            return
```

Return `no value` to the caller. Within `main`.

### Line 50

```text
        config = FabricConfig.from_env()
```

Set `config` from `FabricConfig.from_env()`. Within `main`.

### Line 51

```text
        if args.command == "init":
```

Select the branch using `args.command == "init"`. Within `main`.

### Line 52

```text
            config = config.model_copy(update={"database": "default"})
```

Set `config` from `config.model_copy(update={"database": "default"})`. Within `main`.

### Line 53

```text
        output: Any
```

Declare `output` as `Any` with `no value`. Within `main`.

### Line 54

```text
        with FabricClient(config) as client:
```

Enter resource context `FabricClient(config)` and run its cleanup on exit. Within `main`.

### Line 55

```text
            if args.command == "init":
```

Select the branch using `args.command == "init"`. Within `main`.

### Line 56

```text
                from ai_fabric.schema import statements
```

Import `statements` from `ai_fabric.schema`. Within `main`.

### Line 57

```text

```

Separate logical steps without changing execution.

### Line 58

```text
                for sql in statements(FabricConfig.from_env().database):
```

Process each `sql` from `statements(FabricConfig.from_env().database)`. Within `main`.

### Line 59

```text
                    client.command(sql)
```

Evaluate `client.command(sql)` for its documented operation or side effect. Within `main`.

### Line 60

```text
                output = {"status": "initialized"}
```

Set `output` from `{"status": "initialized"}`. Within `main`.

### Line 61

```text
            elif args.command == "ingest":
```

Select the branch using `args.command == "ingest"`. Within `main`.

### Line 62

```text
                output = client.insert_documents(
```

Set `output` from `client.insert_documents(                     &#91;Document.model_validate(row) for row in json.loads(args.file.read_text())&#93;                 ).model_dump(mode="json")`. Within `main`.

### Line 63

```text
                    [Document.model_validate(row) for row in json.loads(args.file.read_text())]
```

Set `output` from `client.insert_documents(                     &#91;Document.model_validate(row) for row in json.loads(args.file.read_text())&#93;                 ).model_dump(mode="json")`. Within `main`.

### Line 64

```text
                ).model_dump(mode="json")
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 65

```text
            elif args.command == "features-load":
```

Select the branch using `args.command == "features-load"`. Within `main`.

### Line 66

```text
                output = client.insert_features(
```

Set `output` from `client.insert_features(                     &#91;FeatureEvent.model_validate(row) for row in json.loads(args.file.read_text())&#93;                 ).model_dump(mode="json")`. Within `main`.

### Line 67

```text
                    [FeatureEvent.model_validate(row) for row in json.loads(args.file.read_text())]
```

Set `output` from `client.insert_features(                     &#91;FeatureEvent.model_validate(row) for row in json.loads(args.file.read_text())&#93;                 ).model_dump(mode="json")`. Within `main`.

### Line 68

```text
                ).model_dump(mode="json")
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 69

```text
            elif args.command == "features-as-of":
```

Select the branch using `args.command == "features-as-of"`. Within `main`.

### Line 70

```text
                output = [
```

Set `output` from `&#91;                     row.model_dump(mode="json")                     for row in client.get_features_as_of(args.entity, args.names, at=args.at)                 &#93;`. Within `main`.

### Line 71

```text
                    row.model_dump(mode="json")
```

Set `output` from `&#91;                     row.model_dump(mode="json")                     for row in client.get_features_as_of(args.entity, args.names, at=args.at)                 &#93;`. Within `main`.

### Line 72

```text
                    for row in client.get_features_as_of(args.entity, args.names, at=args.at)
```

Set `output` from `&#91;                     row.model_dump(mode="json")                     for row in client.get_features_as_of(args.entity, args.names, at=args.at)                 &#93;`. Within `main`.

### Line 73

```text
                ]
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 74

```text
            elif args.command == "search":
```

Select the branch using `args.command == "search"`. Within `main`.

### Line 75

```text
                output = [
```

Set `output` from `&#91;                     hit.model_dump(mode="json")                     for hit in client.search_vectors(args.vector, k=args.k)                 &#93;`. Within `main`.

### Line 76

```text
                    hit.model_dump(mode="json")
```

Set `output` from `&#91;                     hit.model_dump(mode="json")                     for hit in client.search_vectors(args.vector, k=args.k)                 &#93;`. Within `main`.

### Line 77

```text
                    for hit in client.search_vectors(args.vector, k=args.k)
```

Set `output` from `&#91;                     hit.model_dump(mode="json")                     for hit in client.search_vectors(args.vector, k=args.k)                 &#93;`. Within `main`.

### Line 78

```text
                ]
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 79

```text
            else:
```

Select the branch using `args.command == "search"`. Within `main`.

### Line 80

```text
                from ai_fabric.rag import ExtractiveRag
```

Import `ExtractiveRag` from `ai_fabric.rag`. Within `main`.

### Line 81

```text

```

Separate logical steps without changing execution.

### Line 82

```text
                output = ExtractiveRag(client).answer(args.vector, k=args.k).model_dump(mode="json")
```

Set `output` from `ExtractiveRag(client).answer(args.vector, k=args.k).model_dump(mode="json")`. Within `main`.

### Line 83

```text
        print(json.dumps(output))
```

Evaluate `print(json.dumps(output))` for its documented operation or side effect. Within `main`.

### Line 84

```text
    except (FabricError, ValueError, OSError):
```

Handle `(FabricError, ValueError, OSError)` failures in the bounded recovery path. Within `main`.

### Line 85

```text
        print("operation failed; check configuration, input, and service health", file=sys.stderr)
```

Evaluate `print("operation failed; check configuration, input, and service health", file=sys.stderr)` for its documented operation or side effect. Within `main`.

### Line 86

```text
        raise SystemExit(1) from None
```

Stop this path with `SystemExit(1)`; preserve the failure rather than reporting success. Within `main`.
