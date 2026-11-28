# `examples/scheduler.py`

Generated; edit the source or generator, then regenerate.

Purpose: bounded periodic work.

SHA-256: `138f5b8aaf1e7409cdfb5ee3fc34f5b3fd9029e60c12766cc37915bcbc912f0d` · 29 source lines.

[Source](../../../examples/scheduler.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Finite scheduler example: periodically run a tenant-scoped feature retrieval."""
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
import time
```

Load dependencies: `time`. At module initialization.

### Line 5

```text
from datetime import UTC, datetime
```

Import `UTC, datetime` from `datetime`. At module initialization.

### Line 6

```text

```

Separate logical steps without changing execution.

### Line 7

```text
from ai_fabric import FabricClient, FabricConfig
```

Import `FabricClient, FabricConfig` from `ai_fabric`. At module initialization.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text

```

Separate logical steps without changing execution.

### Line 10

```text
def main() -> None:
```

Define `main()` with return type `None`.

### Line 11

```text
    parser = argparse.ArgumentParser(description=__doc__)
```

Set `parser` from `argparse.ArgumentParser(description=__doc__)`. Within `main`.

### Line 12

```text
    parser.add_argument("--iterations", type=int, default=3)
```

Evaluate `parser.add_argument("--iterations", type=int, default=3)` for its documented operation or side effect. Within `main`.

### Line 13

```text
    parser.add_argument("--interval", type=float, default=1)
```

Evaluate `parser.add_argument("--interval", type=float, default=1)` for its documented operation or side effect. Within `main`.

### Line 14

```text
    args = parser.parse_args()
```

Set `args` from `parser.parse_args()`. Within `main`.

### Line 15

```text
    if not 1 <= args.iterations <= 100 or not 0 <= args.interval <= 60:
```

Select the branch using `not 1 <= args.iterations <= 100 or not 0 <= args.interval <= 60`. Within `main`.

### Line 16

```text
        parser.error("iterations must be 1–100 and interval 0–60 seconds")
```

Evaluate `parser.error("iterations must be 1–100 and interval 0–60 seconds")` for its documented operation or side effect. Within `main`.

### Line 17

```text
    with FabricClient(FabricConfig.from_env()) as client:
```

Enter resource context `FabricClient(FabricConfig.from_env())` and run its cleanup on exit. Within `main`.

### Line 18

```text
        for index in range(args.iterations):
```

Process each `index` from `range(args.iterations)`. Within `main`.

### Line 19

```text
            now = datetime.now(UTC)
```

Set `now` from `datetime.now(UTC)`. Within `main`.

### Line 20

```text
            values = client.get_features_as_of(
```

Set `values` from `client.get_features_as_of(                 "example-entity", &#91;"temperature"&#93;, at=now, available_at=now             )`. Within `main`.

### Line 21

```text
                "example-entity", ["temperature"], at=now, available_at=now
```

Set `values` from `client.get_features_as_of(                 "example-entity", &#91;"temperature"&#93;, at=now, available_at=now             )`. Within `main`.

### Line 22

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 23

```text
            print([value.model_dump(mode="json") for value in values])
```

Evaluate `print(&#91;value.model_dump(mode="json") for value in values&#93;)` for its documented operation or side effect. Within `main`.

### Line 24

```text
            if index + 1 < args.iterations:
```

Select the branch using `index + 1 < args.iterations`. Within `main`.

### Line 25

```text
                time.sleep(args.interval)
```

Evaluate `time.sleep(args.interval)` for its documented operation or side effect. Within `main`.

### Line 26

```text

```

Separate logical steps without changing execution.

### Line 27

```text

```

Separate logical steps without changing execution.

### Line 28

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 29

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. At module initialization.
