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


def test_local_generation_and_stale_output_detection(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    tool = generator()
    source = tmp_path / "sample.py"
    source.write_text("value = 1\n")
    (tmp_path / "README.md").write_text("[Source](sample.py)\n")
    output = tmp_path / "docs" / "source-walkthrough"
    monkeypatch.setattr(tool, "ROOT", tmp_path)
    monkeypatch.setattr(tool, "OUTPUT", output)
    monkeypatch.setattr(tool.sys, "argv", ["documentation.py", "check"])
    assert tool.main() == 1
    assert "stale or missing" in capsys.readouterr().err

    monkeypatch.setattr(tool.sys, "argv", ["documentation.py", "generate"])
    assert tool.main() == 0
    assert (output / "index.md").is_file()
    monkeypatch.setattr(tool.sys, "argv", ["documentation.py", "check"])
    assert tool.main() == 0

    source.write_text("value = 2\n")
    assert tool.main() == 1
    assert "stale or missing" in capsys.readouterr().err
