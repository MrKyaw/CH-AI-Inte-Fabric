# `tests/contract/test_embeddings.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `ba302726e91d54a7d1abfdbe42902d136e8291d0af1c1fdb25e94ecbc452250b` · 32 source lines.

[Source](../../../../tests/contract/test_embeddings.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Model boundary failures are explicit; these do not measure real model quality."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 4

```text
from types import SimpleNamespace
```

Import `SimpleNamespace` from `types`. At module initialization.

### Line 5

```text
from typing import Any
```

Import `Any` from `typing`. At module initialization.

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
from ai_fabric.embeddings import LocalEmbedder
```

Import `LocalEmbedder` from `ai_fabric.embeddings`. At module initialization.

### Line 10

```text
from ai_fabric.errors import FabricError
```

Import `FabricError` from `ai_fabric.errors`. At module initialization.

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
def test_offline_missing_model_is_actionable(tmp_path: Path) -> None:
```

Define `test_offline_missing_model_is_actionable(tmp_path: Path)` with return type `None`.

### Line 14

```text
    with pytest.raises(FabricError, match="download it once"):
```

Enter resource context `pytest.raises(FabricError, match="download it once")` and run its cleanup on exit. Within `test_offline_missing_model_is_actionable`.

### Line 15

```text
        LocalEmbedder(cache_dir=tmp_path, offline=True)
```

Evaluate `LocalEmbedder(cache_dir=tmp_path, offline=True)` for its documented operation or side effect. Within `test_offline_missing_model_is_actionable`.

### Line 16

```text

```

Separate logical steps without changing execution.

### Line 17

```text

```

Separate logical steps without changing execution.

### Line 18

```text
def test_invalid_inputs_and_computation_failure_are_bounded() -> None:
```

Define `test_invalid_inputs_and_computation_failure_are_bounded()` with return type `None`.

### Line 19

```text
    embedder = object.__new__(LocalEmbedder)
```

Set `embedder` from `object.__new__(LocalEmbedder)`. Within `test_invalid_inputs_and_computation_failure_are_bounded`.

### Line 20

```text
    assert embedder.embed([]) == []
```

Require `embedder.embed(&#91;&#93;) == &#91;&#93;`; a false result fails this assertion. Within `test_invalid_inputs_and_computation_failure_are_bounded`.

### Line 21

```text
    with pytest.raises(ValueError, match="characters"):
```

Enter resource context `pytest.raises(ValueError, match="characters")` and run its cleanup on exit. Within `test_invalid_inputs_and_computation_failure_are_bounded`.

### Line 22

```text
        embedder.embed([" " * 10])
```

Evaluate `embedder.embed(&#91;" " * 10&#93;)` for its documented operation or side effect. Within `test_invalid_inputs_and_computation_failure_are_bounded`.

### Line 23

```text
    with pytest.raises(ValueError, match="characters"):
```

Enter resource context `pytest.raises(ValueError, match="characters")` and run its cleanup on exit. Within `test_invalid_inputs_and_computation_failure_are_bounded`.

### Line 24

```text
        embedder.embed(["x" * 100_001])
```

Evaluate `embedder.embed(&#91;"x" * 100_001&#93;)` for its documented operation or side effect. Within `test_invalid_inputs_and_computation_failure_are_bounded`.

### Line 25

```text

```

Separate logical steps without changing execution.

### Line 26

```text
    def failed(*args: Any, **kwargs: Any) -> Any:
```

Define `failed(*args: Any, **kwargs: Any)` with return type `Any`.

### Line 27

```text
        raise RuntimeError("private inference details")
```

Stop this path with `RuntimeError("private inference details")`; preserve the failure rather than reporting success. Within `failed`.

### Line 28

```text

```

Separate logical steps without changing execution.

### Line 29

```text
    embedder._model = SimpleNamespace(embed=failed)  # type: ignore[assignment]
```

Set `embedder._model` from `SimpleNamespace(embed=failed)`. Within `test_invalid_inputs_and_computation_failure_are_bounded`.

### Line 30

```text
    with pytest.raises(FabricError, match="computation failed") as error:
```

Enter resource context `pytest.raises(FabricError, match="computation failed")` and run its cleanup on exit. Within `test_invalid_inputs_and_computation_failure_are_bounded`.

### Line 31

```text
        embedder.embed(["valid input"])
```

Evaluate `embedder.embed(&#91;"valid input"&#93;)` for its documented operation or side effect. Within `test_invalid_inputs_and_computation_failure_are_bounded`.

### Line 32

```text
    assert "private" not in str(error.value)
```

Require `"private" not in str(error.value)`; a false result fails this assertion. Within `test_invalid_inputs_and_computation_failure_are_bounded`.
