# `tests/unit/test_documentation.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `858684f83122d599843564110c0545fe8c26a9f5f69898641ab860f560f19f61` · 43 source lines.

[Source](../../../../tests/unit/test_documentation.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Source explanations preserve spelling instead of depending on AST printer versions."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import ast
```

Load dependencies: `ast`. At module initialization.

### Line 4

```text
import importlib.util
```

Load dependencies: `importlib.util`. At module initialization.

### Line 5

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 6

```text
from types import ModuleType
```

Import `ModuleType` from `types`. At module initialization.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text
import pytest
```

Load dependencies: `pytest`. At module initialization.

### Line 9

```text

```

Separate logical steps without changing execution.

### Line 10

```text

```

Separate logical steps without changing execution.

### Line 11

```text
def generator() -> ModuleType:
```

Define `generator()` with return type `ModuleType`.

### Line 12

```text
    path = Path(__file__).parents[2] / "tools" / "documentation.py"
```

Set `path` from `Path(__file__).parents&#91;2&#93; / "tools" / "documentation.py"`. Within `generator`.

### Line 13

```text
    spec = importlib.util.spec_from_file_location("fabric_documentation", path)
```

Set `spec` from `importlib.util.spec_from_file_location("fabric_documentation", path)`. Within `generator`.

### Line 14

```text
    assert spec is not None and spec.loader is not None
```

Require `spec is not None and spec.loader is not None`; a false result fails this assertion. Within `generator`.

### Line 15

```text
    module = importlib.util.module_from_spec(spec)
```

Set `module` from `importlib.util.module_from_spec(spec)`. Within `generator`.

### Line 16

```text
    spec.loader.exec_module(module)
```

Evaluate `spec.loader.exec_module(module)` for its documented operation or side effect. Within `generator`.

### Line 17

```text
    return module
```

Return `module` to the caller. Within `generator`.

### Line 18

```text

```

Separate logical steps without changing execution.

### Line 19

```text

```

Separate logical steps without changing execution.

### Line 20

```text
@pytest.mark.parametrize(
```

Complete Python expression syntax used by the surrounding operation.

### Line 21

```text
    "expression",
```

Complete Python expression syntax used by the surrounding operation.

### Line 22

```text
    ['f"SELECT {name} WHERE tenant = {tenant!r}"', "f'''line one\n{value}\nline two'''"],
```

Complete Python expression syntax used by the surrounding operation.

### Line 23

```text
)
```

Complete Python expression syntax used by the surrounding operation.

### Line 24

```text
def test_located_expression_uses_source_not_patch_specific_printer(
```

Define `test_located_expression_uses_source_not_patch_specific_printer(expression: str, monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 25

```text
    expression: str, monkeypatch: pytest.MonkeyPatch
```

Define `test_located_expression_uses_source_not_patch_specific_printer(expression: str, monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 26

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_located_expression_uses_source_not_patch_specific_printer`.

### Line 27

```text
    tool = generator()
```

Set `tool` from `generator()`. Within `test_located_expression_uses_source_not_patch_specific_printer`.

### Line 28

```text
    nodes, _ = tool.python_context("query = " + expression)
```

Set `nodes, _` from `tool.python_context("query = " + expression)`. Within `test_located_expression_uses_source_not_patch_specific_printer`.

### Line 29

```text
    assignment = next(node for node in nodes if isinstance(node, ast.Assign))
```

Set `assignment` from `next(node for node in nodes if isinstance(node, ast.Assign))`. Within `test_located_expression_uses_source_not_patch_specific_printer`.

### Line 30

```text

```

Separate logical steps without changing execution.

### Line 31

```text
    def forbidden_printer(_: ast.AST) -> str:
```

Define `forbidden_printer(_: ast.AST)` with return type `str`.

### Line 32

```text
        raise AssertionError("located expressions must preserve source spelling")
```

Stop this path with `AssertionError("located expressions must preserve source spelling")`; preserve the failure rather than reporting success. Within `forbidden_printer`.

### Line 33

```text

```

Separate logical steps without changing execution.

### Line 34

```text
    monkeypatch.setattr(ast, "unparse", forbidden_printer)
```

Evaluate `monkeypatch.setattr(ast, "unparse", forbidden_printer)` for its documented operation or side effect. Within `test_located_expression_uses_source_not_patch_specific_printer`.

### Line 35

```text
    assert tool.expression(assignment.value) == expression.replace("\n", " ")
```

Require `tool.expression(assignment.value) == expression.replace("\n", " ")`; a false result fails this assertion. Within `test_located_expression_uses_source_not_patch_specific_printer`.

### Line 36

```text

```

Separate logical steps without changing execution.

### Line 37

```text

```

Separate logical steps without changing execution.

### Line 38

```text
def test_unlocated_signature_and_missing_expression() -> None:
```

Define `test_unlocated_signature_and_missing_expression()` with return type `None`.

### Line 39

```text
    tool = generator()
```

Set `tool` from `generator()`. Within `test_unlocated_signature_and_missing_expression`.

### Line 40

```text
    function = ast.parse("def sample(value: int = 2) -> None: pass").body[0]
```

Set `function` from `ast.parse("def sample(value: int = 2) -> None: pass").body&#91;0&#93;`. Within `test_unlocated_signature_and_missing_expression`.

### Line 41

```text
    assert isinstance(function, ast.FunctionDef)
```

Require `isinstance(function, ast.FunctionDef)`; a false result fails this assertion. Within `test_unlocated_signature_and_missing_expression`.

### Line 42

```text
    assert tool.expression(function.args) == "value: int=2"
```

Require `tool.expression(function.args) == "value: int=2"`; a false result fails this assertion. Within `test_unlocated_signature_and_missing_expression`.

### Line 43

```text
    assert tool.expression(None) == "no value"
```

Require `tool.expression(None) == "no value"`; a false result fails this assertion. Within `test_unlocated_signature_and_missing_expression`.
