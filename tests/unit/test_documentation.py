"""Source explanations preserve spelling instead of depending on AST printer versions."""

import ast
import importlib.util
from pathlib import Path
from types import ModuleType

import pytest


def generator() -> ModuleType:
    path = Path(__file__).parents[2] / "tools" / "documentation.py"
    spec = importlib.util.spec_from_file_location("fabric_documentation", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize(
    "expression",
    ['f"SELECT {name} WHERE tenant = {tenant!r}"', "f'''line one\n{value}\nline two'''"],
)
def test_located_expression_uses_source_not_patch_specific_printer(
    expression: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    tool = generator()
    nodes, _ = tool.python_context("query = " + expression)
    assignment = next(node for node in nodes if isinstance(node, ast.Assign))

    def forbidden_printer(_: ast.AST) -> str:
        raise AssertionError("located expressions must preserve source spelling")

    monkeypatch.setattr(ast, "unparse", forbidden_printer)
    assert tool.expression(assignment.value) == expression.replace("\n", " ")


def test_unlocated_signature_and_missing_expression() -> None:
    tool = generator()
    function = ast.parse("def sample(value: int = 2) -> None: pass").body[0]
    assert isinstance(function, ast.FunctionDef)
    assert tool.expression(function.args) == "value: int=2"
    assert tool.expression(None) == "no value"
