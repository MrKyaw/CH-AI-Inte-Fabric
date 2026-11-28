# `tools/knowledge_graph.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `bcdd634062c6af1e62764b595ca0a86c1075cb47fc520be48b7aaaeb09c7ba96` · 257 source lines.

[Source](../../../tools/knowledge_graph.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Pinned, manual repository graph builds and dependency-free freshness checks."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from __future__ import annotations
```

Import `annotations` from `__future__`. At module initialization.

### Line 4

```text

```

Separate logical steps without changing execution.

### Line 5

```text
import argparse
```

Load dependencies: `argparse`. At module initialization.

### Line 6

```text
import fnmatch
```

Load dependencies: `fnmatch`. At module initialization.

### Line 7

```text
import hashlib
```

Load dependencies: `hashlib`. At module initialization.

### Line 8

```text
import importlib.metadata
```

Load dependencies: `importlib.metadata`. At module initialization.

### Line 9

```text
import json
```

Load dependencies: `json`. At module initialization.

### Line 10

```text
import os
```

Load dependencies: `os`. At module initialization.

### Line 11

```text
import shutil
```

Load dependencies: `shutil`. At module initialization.

### Line 12

```text
import subprocess
```

Load dependencies: `subprocess`. At module initialization.

### Line 13

```text
import sys
```

Load dependencies: `sys`. At module initialization.

### Line 14

```text
from collections import Counter
```

Import `Counter` from `collections`. At module initialization.

### Line 15

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 16

```text

```

Separate logical steps without changing execution.

### Line 17

```text
ROOT = Path(__file__).resolve().parents[1]
```

Set `ROOT` from `Path(__file__).resolve().parents&#91;1&#93;`. At module initialization.

### Line 18

```text
OUTPUT = ROOT / "graphify-out"
```

Set `OUTPUT` from `ROOT / "graphify-out"`. At module initialization.

### Line 19

```text
VERSION = "0.9.109"
```

Set `VERSION` from `"0.9.109"`. At module initialization.

### Line 20

```text
ENVIRONMENT = ROOT / ".runtime" / "graphify-venv"
```

Set `ENVIRONMENT` from `ROOT / ".runtime" / "graphify-venv"`. At module initialization.

### Line 21

```text
PYTHON = ENVIRONMENT / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
```

Set `PYTHON` from `ENVIRONMENT / ("Scripts/python.exe" if os.name == "nt" else "bin/python")`. At module initialization.

### Line 22

```text

```

Separate logical steps without changing execution.

### Line 23

```text

```

Separate logical steps without changing execution.

### Line 24

```text
def digest(path: Path) -> str:
```

Define `digest(path: Path)` with return type `str`.

### Line 25

```text
    return hashlib.sha256(path.read_bytes()).hexdigest()
```

Return `hashlib.sha256(path.read_bytes()).hexdigest()` to the caller. Within `digest`.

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
def setup() -> None:
```

Define `setup()` with return type `None`.

### Line 29

```text
    uv = shutil.which("uv")
```

Set `uv` from `shutil.which("uv")`. Within `setup`.

### Line 30

```text
    if uv is None:
```

Select the branch using `uv is None`. Within `setup`.

### Line 31

```text
        raise RuntimeError("Install uv before setting up Graphify")
```

Stop this path with `RuntimeError("Install uv before setting up Graphify")`; preserve the failure rather than reporting success. Within `setup`.

### Line 32

```text
    if not PYTHON.exists():
```

Select the branch using `not PYTHON.exists()`. Within `setup`.

### Line 33

```text
        subprocess.run([uv, "venv", "--python", "3.12", str(ENVIRONMENT)], check=True)  # noqa: S603
```

Evaluate `subprocess.run(&#91;uv, "venv", "--python", "3.12", str(ENVIRONMENT)&#93;, check=True)` for its documented operation or side effect. Within `setup`.

### Line 34

```text
    subprocess.run(  # noqa: S603 -- fixed version, isolated project environment
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed version, isolated project environment         &#91;uv, "pip", "install", "--python", str(PYTHON), f"graphifyy=={VERSION}"&#93;, check=True     )` for its documented operation or side effect. Within `setup`.

### Line 35

```text
        [uv, "pip", "install", "--python", str(PYTHON), f"graphifyy=={VERSION}"], check=True
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed version, isolated project environment         &#91;uv, "pip", "install", "--python", str(PYTHON), f"graphifyy=={VERSION}"&#93;, check=True     )` for its documented operation or side effect. Within `setup`.

### Line 36

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `setup`.

### Line 37

```text

```

Separate logical steps without changing execution.

### Line 38

```text

```

Separate logical steps without changing execution.

### Line 39

```text
def check(root: Path = ROOT) -> dict[str, int]:
```

Define `check(root: Path=ROOT)` with return type `dict&#91;str, int&#93;`.

### Line 40

```text
    """Reject stale sources, invalid links, missing artifacts, and absolute paths."""
```

Document the purpose and behavior of `check`.

### Line 41

```text
    output = root / "graphify-out"
```

Set `output` from `root / "graphify-out"`. Within `check`.

### Line 42

```text
    manifest = json.loads((output / "source-manifest.json").read_text())
```

Set `manifest` from `json.loads((output / "source-manifest.json").read_text())`. Within `check`.

### Line 43

```text
    for relative, expected in manifest["files"].items():
```

Process each `relative, expected` from `manifest&#91;"files"&#93;.items()`. Within `check`.

### Line 44

```text
        path = root / relative
```

Set `path` from `root / relative`. Within `check`.

### Line 45

```text
        if Path(relative).is_absolute() or not path.resolve().is_relative_to(root.resolve()):
```

Select the branch using `Path(relative).is_absolute() or not path.resolve().is_relative_to(root.resolve())`. Within `check`.

### Line 46

```text
            raise ValueError(f"nonportable source path: {relative}")
```

Stop this path with `ValueError(f"nonportable source path: {relative}")`; preserve the failure rather than reporting success. Within `check`.

### Line 47

```text
        if not path.is_file() or digest(path) != expected:
```

Select the branch using `not path.is_file() or digest(path) != expected`. Within `check`.

### Line 48

```text
            raise ValueError(f"graph is stale: {relative}; refresh it manually")
```

Stop this path with `ValueError(f"graph is stale: {relative}; refresh it manually")`; preserve the failure rather than reporting success. Within `check`.

### Line 49

```text
    patterns = (
```

Set `patterns` from `(root / ".graphifyignore").read_text().splitlines()         if (root / ".graphifyignore").exists()         else &#91;"graphify-out/"&#93;`. Within `check`.

### Line 50

```text
        (root / ".graphifyignore").read_text().splitlines()
```

Set `patterns` from `(root / ".graphifyignore").read_text().splitlines()         if (root / ".graphifyignore").exists()         else &#91;"graphify-out/"&#93;`. Within `check`.

### Line 51

```text
        if (root / ".graphifyignore").exists()
```

Set `patterns` from `(root / ".graphifyignore").read_text().splitlines()         if (root / ".graphifyignore").exists()         else &#91;"graphify-out/"&#93;`. Within `check`.

### Line 52

```text
        else ["graphify-out/"]
```

Set `patterns` from `(root / ".graphifyignore").read_text().splitlines()         if (root / ".graphifyignore").exists()         else &#91;"graphify-out/"&#93;`. Within `check`.

### Line 53

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `check`.

### Line 54

```text
    for directory, subdirs, names in os.walk(root):
```

Process each `directory, subdirs, names` from `os.walk(root)`. Within `check`.

### Line 55

```text
        base = Path(directory)
```

Set `base` from `Path(directory)`. Within `check`.

### Line 56

```text
        subdirs[:] = [
```

Set `subdirs&#91;:&#93;` from `&#91;             name             for name in subdirs             if not any(                 fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))                 or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))                 for pattern in patterns                 if pattern and not pattern.startswith("#")             )         &#93;`. Within `check`.

### Line 57

```text
            name
```

Set `subdirs&#91;:&#93;` from `&#91;             name             for name in subdirs             if not any(                 fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))                 or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))                 for pattern in patterns                 if pattern and not pattern.startswith("#")             )         &#93;`. Within `check`.

### Line 58

```text
            for name in subdirs
```

Set `subdirs&#91;:&#93;` from `&#91;             name             for name in subdirs             if not any(                 fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))                 or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))                 for pattern in patterns                 if pattern and not pattern.startswith("#")             )         &#93;`. Within `check`.

### Line 59

```text
            if not any(
```

Set `subdirs&#91;:&#93;` from `&#91;             name             for name in subdirs             if not any(                 fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))                 or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))                 for pattern in patterns                 if pattern and not pattern.startswith("#")             )         &#93;`. Within `check`.

### Line 60

```text
                fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))
```

Set `subdirs&#91;:&#93;` from `&#91;             name             for name in subdirs             if not any(                 fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))                 or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))                 for pattern in patterns                 if pattern and not pattern.startswith("#")             )         &#93;`. Within `check`.

### Line 61

```text
                or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))
```

Set `subdirs&#91;:&#93;` from `&#91;             name             for name in subdirs             if not any(                 fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))                 or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))                 for pattern in patterns                 if pattern and not pattern.startswith("#")             )         &#93;`. Within `check`.

### Line 62

```text
                for pattern in patterns
```

Set `subdirs&#91;:&#93;` from `&#91;             name             for name in subdirs             if not any(                 fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))                 or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))                 for pattern in patterns                 if pattern and not pattern.startswith("#")             )         &#93;`. Within `check`.

### Line 63

```text
                if pattern and not pattern.startswith("#")
```

Set `subdirs&#91;:&#93;` from `&#91;             name             for name in subdirs             if not any(                 fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))                 or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))                 for pattern in patterns                 if pattern and not pattern.startswith("#")             )         &#93;`. Within `check`.

### Line 64

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `check`.

### Line 65

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `check`.

### Line 66

```text
        for name in names:
```

Process each `name` from `names`. Within `check`.

### Line 67

```text
            path = base / name
```

Set `path` from `base / name`. Within `check`.

### Line 68

```text
            if path.suffix.lower() in {".py", ".md"}:
```

Select the branch using `path.suffix.lower() in {".py", ".md"}`. Within `check`.

### Line 69

```text
                relative = path.relative_to(root).as_posix()
```

Set `relative` from `path.relative_to(root).as_posix()`. Within `check`.

### Line 70

```text
                if relative not in manifest["files"]:
```

Select the branch using `relative not in manifest&#91;"files"&#93;`. Within `check`.

### Line 71

```text
                    raise ValueError(f"new source is not indexed: {relative}")
```

Stop this path with `ValueError(f"new source is not indexed: {relative}")`; preserve the failure rather than reporting success. Within `check`.

### Line 72

```text
    for relative, expected in manifest["artifacts"].items():
```

Process each `relative, expected` from `manifest&#91;"artifacts"&#93;.items()`. Within `check`.

### Line 73

```text
        artifact = output / relative
```

Set `artifact` from `output / relative`. Within `check`.

### Line 74

```text
        if not artifact.resolve().is_relative_to(output.resolve()):
```

Select the branch using `not artifact.resolve().is_relative_to(output.resolve())`. Within `check`.

### Line 75

```text
            raise ValueError("graph artifact escapes its output directory")
```

Stop this path with `ValueError("graph artifact escapes its output directory")`; preserve the failure rather than reporting success. Within `check`.

### Line 76

```text
        if digest(artifact) != expected:
```

Select the branch using `digest(artifact) != expected`. Within `check`.

### Line 77

```text
            raise ValueError(f"graph artifact changed: {relative}; rebuild before publishing")
```

Stop this path with `ValueError(f"graph artifact changed: {relative}; rebuild before publishing")`; preserve the failure rather than reporting success. Within `check`.

### Line 78

```text
    graph = json.loads((output / "graph.json").read_text())
```

Set `graph` from `json.loads((output / "graph.json").read_text())`. Within `check`.

### Line 79

```text
    nodes = graph["nodes"]
```

Set `nodes` from `graph&#91;"nodes"&#93;`. Within `check`.

### Line 80

```text
    ids = {node["id"] for node in nodes}
```

Set `ids` from `{node&#91;"id"&#93; for node in nodes}`. Within `check`.

### Line 81

```text
    if not ids or len(ids) != len(nodes):
```

Select the branch using `not ids or len(ids) != len(nodes)`. Within `check`.

### Line 82

```text
        raise ValueError("graph nodes must be nonempty and unique")
```

Stop this path with `ValueError("graph nodes must be nonempty and unique")`; preserve the failure rather than reporting success. Within `check`.

### Line 83

```text
    links = graph.get("links", graph.get("edges", []))
```

Set `links` from `graph.get("links", graph.get("edges", &#91;&#93;))`. Within `check`.

### Line 84

```text
    for edge in links:
```

Process each `edge` from `links`. Within `check`.

### Line 85

```text
        if edge["source"] not in ids or edge["target"] not in ids:
```

Select the branch using `edge&#91;"source"&#93; not in ids or edge&#91;"target"&#93; not in ids`. Within `check`.

### Line 86

```text
            raise ValueError("graph contains a dangling edge")
```

Stop this path with `ValueError("graph contains a dangling edge")`; preserve the failure rather than reporting success. Within `check`.

### Line 87

```text
    for node in nodes:
```

Process each `node` from `nodes`. Within `check`.

### Line 88

```text
        source = node.get("source_file")
```

Set `source` from `node.get("source_file")`. Within `check`.

### Line 89

```text
        if source and (Path(source).is_absolute() or source not in manifest["files"]):
```

Select the branch using `source and (Path(source).is_absolute() or source not in manifest&#91;"files"&#93;)`. Within `check`.

### Line 90

```text
            raise ValueError(f"graph source is outside indexed corpus: {source}")
```

Stop this path with `ValueError(f"graph source is outside indexed corpus: {source}")`; preserve the failure rather than reporting success. Within `check`.

### Line 91

```text
    return {"nodes": len(nodes), "edges": len(links), "sources": len(manifest["files"])}
```

Return `{"nodes": len(nodes), "edges": len(links), "sources": len(manifest&#91;"files"&#93;)}` to the caller. Within `check`.

### Line 92

```text

```

Separate logical steps without changing execution.

### Line 93

```text

```

Separate logical steps without changing execution.

### Line 94

```text
def build(force: bool) -> None:
```

Define `build(force: bool)` with return type `None`.

### Line 95

```text
    from graphify.analyze import god_nodes, suggest_questions, surprising_connections
```

Import `god_nodes, suggest_questions, surprising_connections` from `graphify.analyze`. Within `build`.

### Line 96

```text
    from graphify.build import build_from_json
```

Import `build_from_json` from `graphify.build`. Within `build`.

### Line 97

```text
    from graphify.cluster import cluster, score_all
```

Import `cluster, score_all` from `graphify.cluster`. Within `build`.

### Line 98

```text
    from graphify.detect import detect
```

Import `detect` from `graphify.detect`. Within `build`.

### Line 99

```text
    from graphify.diagnostics import diagnose_extraction, format_diagnostic_report
```

Import `diagnose_extraction, format_diagnostic_report` from `graphify.diagnostics`. Within `build`.

### Line 100

```text
    from graphify.export import to_html, to_json
```

Import `to_html, to_json` from `graphify.export`. Within `build`.

### Line 101

```text
    from graphify.extract import extract
```

Import `extract` from `graphify.extract`. Within `build`.

### Line 102

```text
    from graphify.report import generate
```

Import `generate` from `graphify.report`. Within `build`.

### Line 103

```text

```

Separate logical steps without changing execution.

### Line 104

```text
    if importlib.metadata.version("graphifyy") != VERSION:
```

Select the branch using `importlib.metadata.version("graphifyy") != VERSION`. Within `build`.

### Line 105

```text
        raise RuntimeError("Graphify version mismatch; run the setup command")
```

Stop this path with `RuntimeError("Graphify version mismatch; run the setup command")`; preserve the failure rather than reporting success. Within `build`.

### Line 106

```text
    excludes = (ROOT / ".graphifyignore").read_text().splitlines()
```

Set `excludes` from `(ROOT / ".graphifyignore").read_text().splitlines()`. Within `build`.

### Line 107

```text
    detection = detect(ROOT, extra_excludes=excludes)
```

Set `detection` from `detect(ROOT, extra_excludes=excludes)`. Within `build`.

### Line 108

```text
    documents = {Path(path).relative_to(ROOT).as_posix() for path in detection["files"]["document"]}
```

Set `documents` from `{Path(path).relative_to(ROOT).as_posix() for path in detection&#91;"files"&#93;&#91;"document"&#93;}`. Within `build`.

### Line 109

```text
    semantic_path = OUTPUT / "semantic.json"
```

Set `semantic_path` from `OUTPUT / "semantic.json"`. Within `build`.

### Line 110

```text
    semantics = json.loads(semantic_path.read_text())
```

Set `semantics` from `json.loads(semantic_path.read_text())`. Within `build`.

### Line 111

```text
    if set(semantics["source_hashes"]) != documents:
```

Select the branch using `set(semantics&#91;"source_hashes"&#93;) != documents`. Within `build`.

### Line 112

```text
        raise ValueError("document corpus changed; ask the assistant to refresh semantic.json")
```

Stop this path with `ValueError("document corpus changed; ask the assistant to refresh semantic.json")`; preserve the failure rather than reporting success. Within `build`.

### Line 113

```text
    for source, expected in semantics["source_hashes"].items():
```

Process each `source, expected` from `semantics&#91;"source_hashes"&#93;.items()`. Within `build`.

### Line 114

```text
        if digest(ROOT / source) != expected:
```

Select the branch using `digest(ROOT / source) != expected`. Within `build`.

### Line 115

```text
            raise ValueError(f"semantic extraction is stale: {source}; reread it before refreshing")
```

Stop this path with `ValueError(f"semantic extraction is stale: {source}; reread it before refreshing")`; preserve the failure rather than reporting success. Within `build`.

### Line 116

```text
    code = [Path(path) for path in detection["files"]["code"]]
```

Set `code` from `&#91;Path(path) for path in detection&#91;"files"&#93;&#91;"code"&#93;&#93;`. Within `build`.

### Line 117

```text
    # Sequential parsing avoids spawn/main-module issues and is fast for this repository.
```

Record the implementation rationale or boundary: Sequential parsing avoids spawn/main-module issues and is fast for this repository.

### Line 118

```text
    structural = extract(code, cache_root=ROOT, root=ROOT, parallel=False)
```

Set `structural` from `extract(code, cache_root=ROOT, root=ROOT, parallel=False)`. Within `build`.

### Line 119

```text
    extraction = {
```

Set `extraction` from `{         "nodes": structural&#91;"nodes"&#93; + semantics&#91;"nodes"&#93;,         "edges": structural&#91;"edges"&#93; + semantics&#91;"edges"&#93;,         "hyperedges": semantics.get("hyperedges", &#91;&#93;),     }`. Within `build`.

### Line 120

```text
        "nodes": structural["nodes"] + semantics["nodes"],
```

Set `extraction` from `{         "nodes": structural&#91;"nodes"&#93; + semantics&#91;"nodes"&#93;,         "edges": structural&#91;"edges"&#93; + semantics&#91;"edges"&#93;,         "hyperedges": semantics.get("hyperedges", &#91;&#93;),     }`. Within `build`.

### Line 121

```text
        "edges": structural["edges"] + semantics["edges"],
```

Set `extraction` from `{         "nodes": structural&#91;"nodes"&#93; + semantics&#91;"nodes"&#93;,         "edges": structural&#91;"edges"&#93; + semantics&#91;"edges"&#93;,         "hyperedges": semantics.get("hyperedges", &#91;&#93;),     }`. Within `build`.

### Line 122

```text
        "hyperedges": semantics.get("hyperedges", []),
```

Set `extraction` from `{         "nodes": structural&#91;"nodes"&#93; + semantics&#91;"nodes"&#93;,         "edges": structural&#91;"edges"&#93; + semantics&#91;"edges"&#93;,         "hyperedges": semantics.get("hyperedges", &#91;&#93;),     }`. Within `build`.

### Line 123

```text
    }
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 124

```text
    for collection in ("nodes", "edges", "hyperedges"):
```

Process each `collection` from `("nodes", "edges", "hyperedges")`. Within `build`.

### Line 125

```text
        for item in extraction[collection]:
```

Process each `item` from `extraction&#91;collection&#93;`. Within `build`.

### Line 126

```text
            source = item.get("source_file")
```

Set `source` from `item.get("source_file")`. Within `build`.

### Line 127

```text
            if source and Path(source).is_absolute():
```

Select the branch using `source and Path(source).is_absolute()`. Within `build`.

### Line 128

```text
                item["source_file"] = Path(source).relative_to(ROOT).as_posix()
```

Set `item&#91;"source_file"&#93;` from `Path(source).relative_to(ROOT).as_posix()`. Within `build`.

### Line 129

```text
    diagnostics = diagnose_extraction(extraction, directed=False, root=ROOT)
```

Set `diagnostics` from `diagnose_extraction(extraction, directed=False, root=ROOT)`. Within `build`.

### Line 130

```text
    print(format_diagnostic_report(diagnostics))
```

Evaluate `print(format_diagnostic_report(diagnostics))` for its documented operation or side effect. Within `build`.

### Line 131

```text
    (OUTPUT / "extraction.json").write_text(json.dumps(extraction, indent=2) + "\n")
```

Evaluate `(OUTPUT / "extraction.json").write_text(json.dumps(extraction, indent=2) + "\n")` for its documented operation or side effect. Within `build`.

### Line 132

```text
    (OUTPUT / "diagnostics.json").write_text(
```

Evaluate `(OUTPUT / "diagnostics.json").write_text(         json.dumps(             {key: value for key, value in diagnostics.items() if isinstance(value, (int, bool))},             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `build`.

### Line 133

```text
        json.dumps(
```

Evaluate `(OUTPUT / "diagnostics.json").write_text(         json.dumps(             {key: value for key, value in diagnostics.items() if isinstance(value, (int, bool))},             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `build`.

### Line 134

```text
            {key: value for key, value in diagnostics.items() if isinstance(value, (int, bool))},
```

Evaluate `(OUTPUT / "diagnostics.json").write_text(         json.dumps(             {key: value for key, value in diagnostics.items() if isinstance(value, (int, bool))},             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `build`.

### Line 135

```text
            indent=2,
```

Evaluate `(OUTPUT / "diagnostics.json").write_text(         json.dumps(             {key: value for key, value in diagnostics.items() if isinstance(value, (int, bool))},             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `build`.

### Line 136

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 137

```text
        + "\n"
```

Evaluate `(OUTPUT / "diagnostics.json").write_text(         json.dumps(             {key: value for key, value in diagnostics.items() if isinstance(value, (int, bool))},             indent=2,         )         + "\n"     )` for its documented operation or side effect. Within `build`.

### Line 138

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 139

```text
    graph = build_from_json(extraction, root=ROOT, directed=False)
```

Set `graph` from `build_from_json(extraction, root=ROOT, directed=False)`. Within `build`.

### Line 140

```text
    communities = cluster(graph)
```

Set `communities` from `cluster(graph)`. Within `build`.

### Line 141

```text
    labels = {}
```

Set `labels` from `{}`. Within `build`.

### Line 142

```text
    for community, members in communities.items():
```

Process each `community, members` from `communities.items()`. Within `build`.

### Line 143

```text
        files = Counter(
```

Set `files` from `Counter(             source             for node in members             if isinstance(source := graph.nodes&#91;node&#93;.get("source_file"), str) and source         )`. Within `build`.

### Line 144

```text
            source
```

Set `files` from `Counter(             source             for node in members             if isinstance(source := graph.nodes&#91;node&#93;.get("source_file"), str) and source         )`. Within `build`.

### Line 145

```text
            for node in members
```

Set `files` from `Counter(             source             for node in members             if isinstance(source := graph.nodes&#91;node&#93;.get("source_file"), str) and source         )`. Within `build`.

### Line 146

```text
            if isinstance(source := graph.nodes[node].get("source_file"), str) and source
```

Set `files` from `Counter(             source             for node in members             if isinstance(source := graph.nodes&#91;node&#93;.get("source_file"), str) and source         )`. Within `build`.

### Line 147

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 148

```text
        stem = Path(files.most_common(1)[0][0]).stem if files else "repository"
```

Set `stem` from `Path(files.most_common(1)&#91;0&#93;&#91;0&#93;).stem if files else "repository"`. Within `build`.

### Line 149

```text
        labels[community] = stem.removeprefix("test_").replace("_", " ").title() + " Connections"
```

Set `labels&#91;community&#93;` from `stem.removeprefix("test_").replace("_", " ").title() + " Connections"`. Within `build`.

### Line 150

```text
    if (OUTPUT / "graph.json").exists() and not force:
```

Select the branch using `(OUTPUT / "graph.json").exists() and not force`. Within `build`.

### Line 151

```text
        old = json.loads((OUTPUT / "graph.json").read_text())
```

Set `old` from `json.loads((OUTPUT / "graph.json").read_text())`. Within `build`.

### Line 152

```text
        if graph.number_of_nodes() < len(old["nodes"]):
```

Select the branch using `graph.number_of_nodes() < len(old&#91;"nodes"&#93;)`. Within `build`.

### Line 153

```text
            raise ValueError("graph would shrink; review removals and rebuild with --force")
```

Stop this path with `ValueError("graph would shrink; review removals and rebuild with --force")`; preserve the failure rather than reporting success. Within `build`.

### Line 154

```text
    if not to_json(
```

Select the branch using `not to_json(         graph, communities, str(OUTPUT / "graph.json"), force=force, community_labels=labels     )`. Within `build`.

### Line 155

```text
        graph, communities, str(OUTPUT / "graph.json"), force=force, community_labels=labels
```

Select the branch using `not to_json(         graph, communities, str(OUTPUT / "graph.json"), force=force, community_labels=labels     )`. Within `build`.

### Line 156

```text
    ):
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 157

```text
        raise RuntimeError("Graphify refused the graph export")
```

Stop this path with `RuntimeError("Graphify refused the graph export")`; preserve the failure rather than reporting success. Within `build`.

### Line 158

```text
    tokens = {
```

Set `tokens` from `{         "input": semantics.get("input_tokens", 0),         "output": semantics.get("output_tokens", 0),     }`. Within `build`.

### Line 159

```text
        "input": semantics.get("input_tokens", 0),
```

Set `tokens` from `{         "input": semantics.get("input_tokens", 0),         "output": semantics.get("output_tokens", 0),     }`. Within `build`.

### Line 160

```text
        "output": semantics.get("output_tokens", 0),
```

Set `tokens` from `{         "input": semantics.get("input_tokens", 0),         "output": semantics.get("output_tokens", 0),     }`. Within `build`.

### Line 161

```text
    }
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 162

```text
    report = generate(
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 163

```text
        graph,
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 164

```text
        communities,
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 165

```text
        score_all(graph, communities),
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 166

```text
        labels,
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 167

```text
        god_nodes(graph)[:5],
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 168

```text
        surprising_connections(graph, communities)[:3],
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 169

```text
        detection,
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 170

```text
        tokens,
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 171

```text
        "AI Integration Fabric",
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 172

```text
        suggested_questions=suggest_questions(graph, communities, labels),
```

Set `report` from `generate(         graph,         communities,         score_all(graph, communities),         labels,         god_nodes(graph)&#91;:5&#93;,         surprising_connections(graph, communities)&#91;:3&#93;,         detection,         tokens,         "AI Integration Fabric",         suggested_questions=suggest_questions(graph, communities, labels),     )`. Within `build`.

### Line 173

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 174

```text
    report = report.replace(
```

Set `report` from `report.replace(         "- Token cost: 0 input · 0 output",         "- Token cost: host semantic usage unavailable; counters are placeholders",     )`. Within `build`.

### Line 175

```text
        "- Token cost: 0 input · 0 output",
```

Set `report` from `report.replace(         "- Token cost: 0 input · 0 output",         "- Token cost: host semantic usage unavailable; counters are placeholders",     )`. Within `build`.

### Line 176

```text
        "- Token cost: host semantic usage unavailable; counters are placeholders",
```

Set `report` from `report.replace(         "- Token cost: 0 input · 0 output",         "- Token cost: host semantic usage unavailable; counters are placeholders",     )`. Within `build`.

### Line 177

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 178

```text
    report += (
```

Update `report` using `Add` and `"\n## Integrity notes\n\nThe normalized graph has no dangling endpoints. "         f"Raw extraction reports {diagnostics.get('dangling_endpoint_edges', 0)} unresolved "         f"references and {diagnostics.get('undirected_same_endpoint_collapsed_edges', 0)} "         "potential parallel-edge collapses in the undirected navigation graph. "         "`extraction.json` preserves the original records; `diagnostics.json` records counts. "         "This index is not a complete runtime call graph.\n"`. Within `build`.

### Line 179

```text
        "\n## Integrity notes\n\nThe normalized graph has no dangling endpoints. "
```

Update `report` using `Add` and `"\n## Integrity notes\n\nThe normalized graph has no dangling endpoints. "         f"Raw extraction reports {diagnostics.get('dangling_endpoint_edges', 0)} unresolved "         f"references and {diagnostics.get('undirected_same_endpoint_collapsed_edges', 0)} "         "potential parallel-edge collapses in the undirected navigation graph. "         "`extraction.json` preserves the original records; `diagnostics.json` records counts. "         "This index is not a complete runtime call graph.\n"`. Within `build`.

### Line 180

```text
        f"Raw extraction reports {diagnostics.get('dangling_endpoint_edges', 0)} unresolved "
```

Update `report` using `Add` and `"\n## Integrity notes\n\nThe normalized graph has no dangling endpoints. "         f"Raw extraction reports {diagnostics.get('dangling_endpoint_edges', 0)} unresolved "         f"references and {diagnostics.get('undirected_same_endpoint_collapsed_edges', 0)} "         "potential parallel-edge collapses in the undirected navigation graph. "         "`extraction.json` preserves the original records; `diagnostics.json` records counts. "         "This index is not a complete runtime call graph.\n"`. Within `build`.

### Line 181

```text
        f"references and {diagnostics.get('undirected_same_endpoint_collapsed_edges', 0)} "
```

Update `report` using `Add` and `"\n## Integrity notes\n\nThe normalized graph has no dangling endpoints. "         f"Raw extraction reports {diagnostics.get('dangling_endpoint_edges', 0)} unresolved "         f"references and {diagnostics.get('undirected_same_endpoint_collapsed_edges', 0)} "         "potential parallel-edge collapses in the undirected navigation graph. "         "`extraction.json` preserves the original records; `diagnostics.json` records counts. "         "This index is not a complete runtime call graph.\n"`. Within `build`.

### Line 182

```text
        "potential parallel-edge collapses in the undirected navigation graph. "
```

Update `report` using `Add` and `"\n## Integrity notes\n\nThe normalized graph has no dangling endpoints. "         f"Raw extraction reports {diagnostics.get('dangling_endpoint_edges', 0)} unresolved "         f"references and {diagnostics.get('undirected_same_endpoint_collapsed_edges', 0)} "         "potential parallel-edge collapses in the undirected navigation graph. "         "`extraction.json` preserves the original records; `diagnostics.json` records counts. "         "This index is not a complete runtime call graph.\n"`. Within `build`.

### Line 183

```text
        "`extraction.json` preserves the original records; `diagnostics.json` records counts. "
```

Update `report` using `Add` and `"\n## Integrity notes\n\nThe normalized graph has no dangling endpoints. "         f"Raw extraction reports {diagnostics.get('dangling_endpoint_edges', 0)} unresolved "         f"references and {diagnostics.get('undirected_same_endpoint_collapsed_edges', 0)} "         "potential parallel-edge collapses in the undirected navigation graph. "         "`extraction.json` preserves the original records; `diagnostics.json` records counts. "         "This index is not a complete runtime call graph.\n"`. Within `build`.

### Line 184

```text
        "This index is not a complete runtime call graph.\n"
```

Update `report` using `Add` and `"\n## Integrity notes\n\nThe normalized graph has no dangling endpoints. "         f"Raw extraction reports {diagnostics.get('dangling_endpoint_edges', 0)} unresolved "         f"references and {diagnostics.get('undirected_same_endpoint_collapsed_edges', 0)} "         "potential parallel-edge collapses in the undirected navigation graph. "         "`extraction.json` preserves the original records; `diagnostics.json` records counts. "         "This index is not a complete runtime call graph.\n"`. Within `build`.

### Line 185

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 186

```text
    report += (
```

Update `report` using `Add` and `"\n## Extraction accounting\n\nSemantic extraction was performed by the assistant. "         "Host-agent token counts are unavailable; zero counters mean unreported usage, "         "not zero token consumption. No external model API was called.\n"`. Within `build`.

### Line 187

```text
        "\n## Extraction accounting\n\nSemantic extraction was performed by the assistant. "
```

Update `report` using `Add` and `"\n## Extraction accounting\n\nSemantic extraction was performed by the assistant. "         "Host-agent token counts are unavailable; zero counters mean unreported usage, "         "not zero token consumption. No external model API was called.\n"`. Within `build`.

### Line 188

```text
        "Host-agent token counts are unavailable; zero counters mean unreported usage, "
```

Update `report` using `Add` and `"\n## Extraction accounting\n\nSemantic extraction was performed by the assistant. "         "Host-agent token counts are unavailable; zero counters mean unreported usage, "         "not zero token consumption. No external model API was called.\n"`. Within `build`.

### Line 189

```text
        "not zero token consumption. No external model API was called.\n"
```

Update `report` using `Add` and `"\n## Extraction accounting\n\nSemantic extraction was performed by the assistant. "         "Host-agent token counts are unavailable; zero counters mean unreported usage, "         "not zero token consumption. No external model API was called.\n"`. Within `build`.

### Line 190

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 191

```text
    (OUTPUT / "GRAPH_REPORT.md").write_text(report.rstrip() + "\n")
```

Evaluate `(OUTPUT / "GRAPH_REPORT.md").write_text(report.rstrip() + "\n")` for its documented operation or side effect. Within `build`.

### Line 192

```text
    (OUTPUT / "labels.json").write_text(json.dumps(labels, indent=2) + "\n")
```

Evaluate `(OUTPUT / "labels.json").write_text(json.dumps(labels, indent=2) + "\n")` for its documented operation or side effect. Within `build`.

### Line 193

```text
    if not to_html(graph, communities, str(OUTPUT / "graph.html"), community_labels=labels):
```

Select the branch using `not to_html(graph, communities, str(OUTPUT / "graph.html"), community_labels=labels)`. Within `build`.

### Line 194

```text
        raise RuntimeError("Graphify refused the HTML export")
```

Stop this path with `RuntimeError("Graphify refused the HTML export")`; preserve the failure rather than reporting success. Within `build`.

### Line 195

```text
    files = {
```

Set `files` from `{         Path(path).relative_to(ROOT).as_posix(): digest(Path(path))         for paths in detection&#91;"files"&#93;.values()         for path in paths     }`. Within `build`.

### Line 196

```text
        Path(path).relative_to(ROOT).as_posix(): digest(Path(path))
```

Set `files` from `{         Path(path).relative_to(ROOT).as_posix(): digest(Path(path))         for paths in detection&#91;"files"&#93;.values()         for path in paths     }`. Within `build`.

### Line 197

```text
        for paths in detection["files"].values()
```

Set `files` from `{         Path(path).relative_to(ROOT).as_posix(): digest(Path(path))         for paths in detection&#91;"files"&#93;.values()         for path in paths     }`. Within `build`.

### Line 198

```text
        for path in paths
```

Set `files` from `{         Path(path).relative_to(ROOT).as_posix(): digest(Path(path))         for paths in detection&#91;"files"&#93;.values()         for path in paths     }`. Within `build`.

### Line 199

```text
    }
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 200

```text
    files[".graphifyignore"] = digest(ROOT / ".graphifyignore")
```

Set `files&#91;".graphifyignore"&#93;` from `digest(ROOT / ".graphifyignore")`. Within `build`.

### Line 201

```text
    artifacts = {
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 202

```text
        name: digest(OUTPUT / name)
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 203

```text
        for name in (
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 204

```text
            "graph.json",
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 205

```text
            "graph.html",
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 206

```text
            "GRAPH_REPORT.md",
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 207

```text
            "semantic.json",
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 208

```text
            "labels.json",
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 209

```text
            "extraction.json",
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 210

```text
            "diagnostics.json",
```

Set `artifacts` from `{         name: digest(OUTPUT / name)         for name in (             "graph.json",             "graph.html",             "GRAPH_REPORT.md",             "semantic.json",             "labels.json",             "extraction.json",             "diagnostics.json",         )     }`. Within `build`.

### Line 211

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 212

```text
    }
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 213

```text
    (OUTPUT / "source-manifest.json").write_text(
```

Evaluate `(OUTPUT / "source-manifest.json").write_text(         json.dumps({"graphify_version": VERSION, "files": files, "artifacts": artifacts}, indent=2)         + "\n"     )` for its documented operation or side effect. Within `build`.

### Line 214

```text
        json.dumps({"graphify_version": VERSION, "files": files, "artifacts": artifacts}, indent=2)
```

Evaluate `(OUTPUT / "source-manifest.json").write_text(         json.dumps({"graphify_version": VERSION, "files": files, "artifacts": artifacts}, indent=2)         + "\n"     )` for its documented operation or side effect. Within `build`.

### Line 215

```text
        + "\n"
```

Evaluate `(OUTPUT / "source-manifest.json").write_text(         json.dumps({"graphify_version": VERSION, "files": files, "artifacts": artifacts}, indent=2)         + "\n"     )` for its documented operation or side effect. Within `build`.

### Line 216

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `build`.

### Line 217

```text
    print(json.dumps(check()))
```

Evaluate `print(json.dumps(check()))` for its documented operation or side effect. Within `build`.

### Line 218

```text

```

Separate logical steps without changing execution.

### Line 219

```text

```

Separate logical steps without changing execution.

### Line 220

```text
def main() -> None:
```

Define `main()` with return type `None`.

### Line 221

```text
    parser = argparse.ArgumentParser(description=__doc__)
```

Set `parser` from `argparse.ArgumentParser(description=__doc__)`. Within `main`.

### Line 222

```text
    parser.add_argument(
```

Evaluate `parser.add_argument(         "command", choices=&#91;"setup", "build", "update", "check", "query", "path", "explain"&#93;     )` for its documented operation or side effect. Within `main`.

### Line 223

```text
        "command", choices=["setup", "build", "update", "check", "query", "path", "explain"]
```

Evaluate `parser.add_argument(         "command", choices=&#91;"setup", "build", "update", "check", "query", "path", "explain"&#93;     )` for its documented operation or side effect. Within `main`.

### Line 224

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 225

```text
    parser.add_argument("arguments", nargs="*")
```

Evaluate `parser.add_argument("arguments", nargs="*")` for its documented operation or side effect. Within `main`.

### Line 226

```text
    parser.add_argument("--force", action="store_true")
```

Evaluate `parser.add_argument("--force", action="store_true")` for its documented operation or side effect. Within `main`.

### Line 227

```text
    args = parser.parse_args()
```

Set `args` from `parser.parse_args()`. Within `main`.

### Line 228

```text
    os.environ["GRAPHIFY_OUT"] = "graphify-out"
```

Set `os.environ&#91;"GRAPHIFY_OUT"&#93;` from `"graphify-out"`. Within `main`.

### Line 229

```text
    if args.command == "setup":
```

Select the branch using `args.command == "setup"`. Within `main`.

### Line 230

```text
        setup()
```

Evaluate `setup()` for its documented operation or side effect. Within `main`.

### Line 231

```text
    elif args.command == "check":
```

Select the branch using `args.command == "check"`. Within `main`.

### Line 232

```text
        print(json.dumps(check()))
```

Evaluate `print(json.dumps(check()))` for its documented operation or side effect. Within `main`.

### Line 233

```text
    elif sys.executable != str(PYTHON) and Path(sys.executable).parent != PYTHON.parent:
```

Select the branch using `sys.executable != str(PYTHON) and Path(sys.executable).parent != PYTHON.parent`. Within `main`.

### Line 234

```text
        if not PYTHON.exists():
```

Select the branch using `not PYTHON.exists()`. Within `main`.

### Line 235

```text
            raise RuntimeError("Run: uv run python tools/knowledge_graph.py setup")
```

Stop this path with `RuntimeError("Run: uv run python tools/knowledge_graph.py setup")`; preserve the failure rather than reporting success. Within `main`.

### Line 236

```text
        subprocess.run([str(PYTHON), str(Path(__file__).resolve()), *sys.argv[1:]], check=True)  # noqa: S603
```

Evaluate `subprocess.run(&#91;str(PYTHON), str(Path(__file__).resolve()), *sys.argv&#91;1:&#93;&#93;, check=True)` for its documented operation or side effect. Within `main`.

### Line 237

```text
    elif args.command in {"build", "update"}:
```

Select the branch using `args.command in {"build", "update"}`. Within `main`.

### Line 238

```text
        build(args.force)
```

Evaluate `build(args.force)` for its documented operation or side effect. Within `main`.

### Line 239

```text
    else:
```

Select the branch using `args.command in {"build", "update"}`. Within `main`.

### Line 240

```text
        check()
```

Evaluate `check()` for its documented operation or side effect. Within `main`.

### Line 241

```text
        subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 242

```text
            [
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 243

```text
                str(PYTHON),
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 244

```text
                "-m",
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 245

```text
                "graphify",
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 246

```text
                args.command,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 247

```text
                *args.arguments,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 248

```text
                "--graph",
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 249

```text
                str(OUTPUT / "graph.json"),
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 250

```text
            ],
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 251

```text
            cwd=ROOT,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 252

```text
            check=True,
```

Evaluate `subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell             &#91;                 str(PYTHON),                 "-m",                 "graphify",                 args.command,                 *args.arguments,                 "--graph",                 str(OUTPUT / "graph.json"),             &#93;,             cwd=ROOT,             check=True,         )` for its documented operation or side effect. Within `main`.

### Line 253

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 254

```text

```

Separate logical steps without changing execution.

### Line 255

```text

```

Separate logical steps without changing execution.

### Line 256

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 257

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. At module initialization.
