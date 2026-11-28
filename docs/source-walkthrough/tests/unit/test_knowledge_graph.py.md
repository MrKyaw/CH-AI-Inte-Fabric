# `tests/unit/test_knowledge_graph.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `ccaae2d0ce6c248bddb8852826e7b9ca639843c70eab6722769e33532b0c9927` · 74 source lines.

[Source](../../../../tests/unit/test_knowledge_graph.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Portable graph manifests reject drift, dangling references, and path escapes."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import importlib.util
```

Load dependencies: `importlib.util`. At module initialization.

### Line 4

```text
import json
```

Load dependencies: `json`. At module initialization.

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
def tool() -> ModuleType:
```

Define `tool()` with return type `ModuleType`.

### Line 12

```text
    path = Path(__file__).parents[2] / "tools" / "knowledge_graph.py"
```

Set `path` from `Path(__file__).parents&#91;2&#93; / "tools" / "knowledge_graph.py"`. Within `tool`.

### Line 13

```text
    spec = importlib.util.spec_from_file_location("knowledge_graph_tool", path)
```

Set `spec` from `importlib.util.spec_from_file_location("knowledge_graph_tool", path)`. Within `tool`.

### Line 14

```text
    assert spec is not None and spec.loader is not None
```

Require `spec is not None and spec.loader is not None`; a false result fails this assertion. Within `tool`.

### Line 15

```text
    module = importlib.util.module_from_spec(spec)
```

Set `module` from `importlib.util.module_from_spec(spec)`. Within `tool`.

### Line 16

```text
    spec.loader.exec_module(module)
```

Evaluate `spec.loader.exec_module(module)` for its documented operation or side effect. Within `tool`.

### Line 17

```text
    return module
```

Return `module` to the caller. Within `tool`.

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
def fixture_graph(root: Path, module: ModuleType) -> Path:
```

Define `fixture_graph(root: Path, module: ModuleType)` with return type `Path`.

### Line 21

```text
    output = root / "graphify-out"
```

Set `output` from `root / "graphify-out"`. Within `fixture_graph`.

### Line 22

```text
    output.mkdir()
```

Evaluate `output.mkdir()` for its documented operation or side effect. Within `fixture_graph`.

### Line 23

```text
    source = root / "sample.py"
```

Set `source` from `root / "sample.py"`. Within `fixture_graph`.

### Line 24

```text
    source.write_text("def entry(): pass\n")
```

Evaluate `source.write_text("def entry(): pass\n")` for its documented operation or side effect. Within `fixture_graph`.

### Line 25

```text
    graph = {"nodes": [{"id": "entry", "source_file": "sample.py"}], "links": []}
```

Set `graph` from `{"nodes": &#91;{"id": "entry", "source_file": "sample.py"}&#93;, "links": &#91;&#93;}`. Within `fixture_graph`.

### Line 26

```text
    (output / "graph.json").write_text(json.dumps(graph))
```

Evaluate `(output / "graph.json").write_text(json.dumps(graph))` for its documented operation or side effect. Within `fixture_graph`.

### Line 27

```text
    manifest = {
```

Set `manifest` from `{         "files": {"sample.py": module.digest(source)},         "artifacts": {"graph.json": module.digest(output / "graph.json")},     }`. Within `fixture_graph`.

### Line 28

```text
        "files": {"sample.py": module.digest(source)},
```

Set `manifest` from `{         "files": {"sample.py": module.digest(source)},         "artifacts": {"graph.json": module.digest(output / "graph.json")},     }`. Within `fixture_graph`.

### Line 29

```text
        "artifacts": {"graph.json": module.digest(output / "graph.json")},
```

Set `manifest` from `{         "files": {"sample.py": module.digest(source)},         "artifacts": {"graph.json": module.digest(output / "graph.json")},     }`. Within `fixture_graph`.

### Line 30

```text
    }
```

Close the multi-line expression for the surrounding statement. Within `fixture_graph`.

### Line 31

```text
    path = output / "source-manifest.json"
```

Set `path` from `output / "source-manifest.json"`. Within `fixture_graph`.

### Line 32

```text
    path.write_text(json.dumps(manifest))
```

Evaluate `path.write_text(json.dumps(manifest))` for its documented operation or side effect. Within `fixture_graph`.

### Line 33

```text
    return path
```

Return `path` to the caller. Within `fixture_graph`.

### Line 34

```text

```

Separate logical steps without changing execution.

### Line 35

```text

```

Separate logical steps without changing execution.

### Line 36

```text
def test_portable_graph_and_source_drift(tmp_path: Path) -> None:
```

Define `test_portable_graph_and_source_drift(tmp_path: Path)` with return type `None`.

### Line 37

```text
    module = tool()
```

Set `module` from `tool()`. Within `test_portable_graph_and_source_drift`.

### Line 38

```text
    fixture_graph(tmp_path, module)
```

Evaluate `fixture_graph(tmp_path, module)` for its documented operation or side effect. Within `test_portable_graph_and_source_drift`.

### Line 39

```text
    assert module.check(tmp_path) == {"nodes": 1, "edges": 0, "sources": 1}
```

Require `module.check(tmp_path) == {"nodes": 1, "edges": 0, "sources": 1}`; a false result fails this assertion. Within `test_portable_graph_and_source_drift`.

### Line 40

```text
    (tmp_path / "sample.py").write_text("def changed(): pass\n")
```

Evaluate `(tmp_path / "sample.py").write_text("def changed(): pass\n")` for its documented operation or side effect. Within `test_portable_graph_and_source_drift`.

### Line 41

```text
    with pytest.raises(ValueError, match="stale"):
```

Enter resource context `pytest.raises(ValueError, match="stale")` and run its cleanup on exit. Within `test_portable_graph_and_source_drift`.

### Line 42

```text
        module.check(tmp_path)
```

Evaluate `module.check(tmp_path)` for its documented operation or side effect. Within `test_portable_graph_and_source_drift`.

### Line 43

```text

```

Separate logical steps without changing execution.

### Line 44

```text

```

Separate logical steps without changing execution.

### Line 45

```text
def test_dangling_edge_even_with_updated_artifact_hash(tmp_path: Path) -> None:
```

Define `test_dangling_edge_even_with_updated_artifact_hash(tmp_path: Path)` with return type `None`.

### Line 46

```text
    module = tool()
```

Set `module` from `tool()`. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 47

```text
    path = fixture_graph(tmp_path, module)
```

Set `path` from `fixture_graph(tmp_path, module)`. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 48

```text
    graph_path = tmp_path / "graphify-out/graph.json"
```

Set `graph_path` from `tmp_path / "graphify-out/graph.json"`. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 49

```text
    graph = json.loads(graph_path.read_text())
```

Set `graph` from `json.loads(graph_path.read_text())`. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 50

```text
    graph["links"] = [{"source": "entry", "target": "missing"}]
```

Set `graph&#91;"links"&#93;` from `&#91;{"source": "entry", "target": "missing"}&#93;`. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 51

```text
    graph_path.write_text(json.dumps(graph))
```

Evaluate `graph_path.write_text(json.dumps(graph))` for its documented operation or side effect. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 52

```text
    manifest = json.loads(path.read_text())
```

Set `manifest` from `json.loads(path.read_text())`. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 53

```text
    manifest["artifacts"]["graph.json"] = module.digest(graph_path)
```

Set `manifest&#91;"artifacts"&#93;&#91;"graph.json"&#93;` from `module.digest(graph_path)`. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 54

```text
    path.write_text(json.dumps(manifest))
```

Evaluate `path.write_text(json.dumps(manifest))` for its documented operation or side effect. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 55

```text
    with pytest.raises(ValueError, match="dangling"):
```

Enter resource context `pytest.raises(ValueError, match="dangling")` and run its cleanup on exit. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 56

```text
        module.check(tmp_path)
```

Evaluate `module.check(tmp_path)` for its documented operation or side effect. Within `test_dangling_edge_even_with_updated_artifact_hash`.

### Line 57

```text

```

Separate logical steps without changing execution.

### Line 58

```text

```

Separate logical steps without changing execution.

### Line 59

```text
def test_artifact_cannot_escape_output_directory(tmp_path: Path) -> None:
```

Define `test_artifact_cannot_escape_output_directory(tmp_path: Path)` with return type `None`.

### Line 60

```text
    module = tool()
```

Set `module` from `tool()`. Within `test_artifact_cannot_escape_output_directory`.

### Line 61

```text
    path = fixture_graph(tmp_path, module)
```

Set `path` from `fixture_graph(tmp_path, module)`. Within `test_artifact_cannot_escape_output_directory`.

### Line 62

```text
    manifest = json.loads(path.read_text())
```

Set `manifest` from `json.loads(path.read_text())`. Within `test_artifact_cannot_escape_output_directory`.

### Line 63

```text
    manifest["artifacts"] = {"../sample.py": module.digest(tmp_path / "sample.py")}
```

Set `manifest&#91;"artifacts"&#93;` from `{"../sample.py": module.digest(tmp_path / "sample.py")}`. Within `test_artifact_cannot_escape_output_directory`.

### Line 64

```text
    path.write_text(json.dumps(manifest))
```

Evaluate `path.write_text(json.dumps(manifest))` for its documented operation or side effect. Within `test_artifact_cannot_escape_output_directory`.

### Line 65

```text
    with pytest.raises(ValueError, match="escapes"):
```

Enter resource context `pytest.raises(ValueError, match="escapes")` and run its cleanup on exit. Within `test_artifact_cannot_escape_output_directory`.

### Line 66

```text
        module.check(tmp_path)
```

Evaluate `module.check(tmp_path)` for its documented operation or side effect. Within `test_artifact_cannot_escape_output_directory`.

### Line 67

```text

```

Separate logical steps without changing execution.

### Line 68

```text

```

Separate logical steps without changing execution.

### Line 69

```text
def test_new_python_source_requires_refresh(tmp_path: Path) -> None:
```

Define `test_new_python_source_requires_refresh(tmp_path: Path)` with return type `None`.

### Line 70

```text
    module = tool()
```

Set `module` from `tool()`. Within `test_new_python_source_requires_refresh`.

### Line 71

```text
    fixture_graph(tmp_path, module)
```

Evaluate `fixture_graph(tmp_path, module)` for its documented operation or side effect. Within `test_new_python_source_requires_refresh`.

### Line 72

```text
    (tmp_path / "new_module.py").write_text("def new_behavior(): pass\n")
```

Evaluate `(tmp_path / "new_module.py").write_text("def new_behavior(): pass\n")` for its documented operation or side effect. Within `test_new_python_source_requires_refresh`.

### Line 73

```text
    with pytest.raises(ValueError, match="not indexed"):
```

Enter resource context `pytest.raises(ValueError, match="not indexed")` and run its cleanup on exit. Within `test_new_python_source_requires_refresh`.

### Line 74

```text
        module.check(tmp_path)
```

Evaluate `module.check(tmp_path)` for its documented operation or side effect. Within `test_new_python_source_requires_refresh`.
