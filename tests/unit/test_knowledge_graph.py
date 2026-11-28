"""Portable graph manifests reject drift, dangling references, and path escapes."""

import importlib.util
import json
from pathlib import Path
from types import ModuleType

import pytest


def tool() -> ModuleType:
    path = Path(__file__).parents[2] / "tools" / "knowledge_graph.py"
    spec = importlib.util.spec_from_file_location("knowledge_graph_tool", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fixture_graph(root: Path, module: ModuleType) -> Path:
    output = root / "graphify-out"
    output.mkdir()
    source = root / "sample.py"
    source.write_text("def entry(): pass\n")
    graph = {"nodes": [{"id": "entry", "source_file": "sample.py"}], "links": []}
    (output / "graph.json").write_text(json.dumps(graph))
    manifest = {
        "files": {"sample.py": module.digest(source)},
        "artifacts": {"graph.json": module.digest(output / "graph.json")},
    }
    path = output / "source-manifest.json"
    path.write_text(json.dumps(manifest))
    return path


def test_portable_graph_and_source_drift(tmp_path: Path) -> None:
    module = tool()
    fixture_graph(tmp_path, module)
    assert module.check(tmp_path) == {"nodes": 1, "edges": 0, "sources": 1}
    (tmp_path / "sample.py").write_text("def changed(): pass\n")
    with pytest.raises(ValueError, match="stale"):
        module.check(tmp_path)


def test_dangling_edge_even_with_updated_artifact_hash(tmp_path: Path) -> None:
    module = tool()
    path = fixture_graph(tmp_path, module)
    graph_path = tmp_path / "graphify-out/graph.json"
    graph = json.loads(graph_path.read_text())
    graph["links"] = [{"source": "entry", "target": "missing"}]
    graph_path.write_text(json.dumps(graph))
    manifest = json.loads(path.read_text())
    manifest["artifacts"]["graph.json"] = module.digest(graph_path)
    path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="dangling"):
        module.check(tmp_path)


def test_artifact_cannot_escape_output_directory(tmp_path: Path) -> None:
    module = tool()
    path = fixture_graph(tmp_path, module)
    manifest = json.loads(path.read_text())
    manifest["artifacts"] = {"../sample.py": module.digest(tmp_path / "sample.py")}
    path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="escapes"):
        module.check(tmp_path)


def test_new_python_source_requires_refresh(tmp_path: Path) -> None:
    module = tool()
    fixture_graph(tmp_path, module)
    (tmp_path / "new_module.py").write_text("def new_behavior(): pass\n")
    with pytest.raises(ValueError, match="not indexed"):
        module.check(tmp_path)
