# `tests/conftest.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `59b29ca88711b4d757cc52d441074f7c8961a4b79b60eba74242a7a7e7d657cc` · 42 source lines.

[Source](../../../tests/conftest.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Opt-in real database fixtures with a unique, isolated schema for every test."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import os
```

Load dependencies: `os`. At module initialization.

### Line 4

```text
from collections.abc import Iterator
```

Import `Iterator` from `collections.abc`. At module initialization.

### Line 5

```text
from uuid import uuid4
```

Import `uuid4` from `uuid`. At module initialization.

### Line 6

```text

```

Separate logical steps without changing execution.

### Line 7

```text
import pytest
```

Load dependencies: `pytest`. At module initialization.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text
from ai_fabric import FabricClient, FabricConfig
```

Import `FabricClient, FabricConfig` from `ai_fabric`. At module initialization.

### Line 10

```text
from ai_fabric.schema import statements
```

Import `statements` from `ai_fabric.schema`. At module initialization.

### Line 11

```text

```

Separate logical steps without changing execution.

### Line 12

```text

```

Separate logical steps without changing execution.

### Line 13

```text
def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
```

Define `pytest_collection_modifyitems(items: list&#91;pytest.Item&#93;)` with return type `None`.

### Line 14

```text
    if os.environ.get("FABRIC_INTEGRATION") != "1":
```

Select the branch using `os.environ.get("FABRIC_INTEGRATION") != "1"`. Within `pytest_collection_modifyitems`.

### Line 15

```text
        for item in items:
```

Process each `item` from `items`. Within `pytest_collection_modifyitems`.

### Line 16

```text
            if "integration" in item.keywords:
```

Select the branch using `"integration" in item.keywords`. Within `pytest_collection_modifyitems`.

### Line 17

```text
                item.add_marker(
```

Evaluate `item.add_marker(                     pytest.mark.skip(reason="set FABRIC_INTEGRATION=1 for real database")                 )` for its documented operation or side effect. Within `pytest_collection_modifyitems`.

### Line 18

```text
                    pytest.mark.skip(reason="set FABRIC_INTEGRATION=1 for real database")
```

Evaluate `item.add_marker(                     pytest.mark.skip(reason="set FABRIC_INTEGRATION=1 for real database")                 )` for its documented operation or side effect. Within `pytest_collection_modifyitems`.

### Line 19

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `pytest_collection_modifyitems`.

### Line 20

```text

```

Separate logical steps without changing execution.

### Line 21

```text

```

Separate logical steps without changing execution.

### Line 22

```text
@pytest.fixture
```

Complete Python expression syntax used by the surrounding operation.

### Line 23

```text
def client() -> Iterator[FabricClient]:
```

Define `client()` with return type `Iterator&#91;FabricClient&#93;`.

### Line 24

```text
    if os.environ.get("FABRIC_INTEGRATION") != "1":
```

Select the branch using `os.environ.get("FABRIC_INTEGRATION") != "1"`. Within `client`.

### Line 25

```text
        pytest.skip("set FABRIC_INTEGRATION=1 for real database")
```

Evaluate `pytest.skip("set FABRIC_INTEGRATION=1 for real database")` for its documented operation or side effect. Within `client`.

### Line 26

```text
    base = FabricConfig.from_env().model_copy(
```

Set `base` from `FabricConfig.from_env().model_copy(         update={"database": "default", "dimensions": 3, "model_version": "test", "batch_size": 2}     )`. Within `client`.

### Line 27

```text
        update={"database": "default", "dimensions": 3, "model_version": "test", "batch_size": 2}
```

Set `base` from `FabricConfig.from_env().model_copy(         update={"database": "default", "dimensions": 3, "model_version": "test", "batch_size": 2}     )`. Within `client`.

### Line 28

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `client`.

### Line 29

```text
    database = "test_" + uuid4().hex
```

Set `database` from `"test_" + uuid4().hex`. Within `client`.

### Line 30

```text
    with FabricClient(base) as admin:
```

Enter resource context `FabricClient(base)` and run its cleanup on exit. Within `client`.

### Line 31

```text
        for sql in statements(database):
```

Process each `sql` from `statements(database)`. Within `client`.

### Line 32

```text
            admin.command(sql)
```

Evaluate `admin.command(sql)` for its documented operation or side effect. Within `client`.

### Line 33

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `client`.

### Line 34

```text
            with FabricClient(base.model_copy(update={"database": database})) as scoped:
```

Enter resource context `FabricClient(base.model_copy(update={"database": database}))` and run its cleanup on exit. Within `client`.

### Line 35

```text
                yield scoped
```

Evaluate `yield scoped` for its documented operation or side effect. Within `client`.

### Line 36

```text
        finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `client`.

### Line 37

```text
            admin.command(f"DROP DATABASE {database} SYNC")
```

Evaluate `admin.command(f"DROP DATABASE {database} SYNC")` for its documented operation or side effect. Within `client`.

### Line 38

```text

```

Separate logical steps without changing execution.

### Line 39

```text

```

Separate logical steps without changing execution.

### Line 40

```text
@pytest.fixture
```

Complete Python expression syntax used by the surrounding operation.

### Line 41

```text
def config(client: FabricClient) -> FabricConfig:
```

Define `config(client: FabricClient)` with return type `FabricConfig`.

### Line 42

```text
    return client.config
```

Return `client.config` to the caller. Within `config`.
