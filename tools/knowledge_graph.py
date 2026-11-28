"""Pinned, manual repository graph builds and dependency-free freshness checks."""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "graphify-out"
VERSION = "0.9.109"
ENVIRONMENT = ROOT / ".runtime" / "graphify-venv"
PYTHON = ENVIRONMENT / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def setup() -> None:
    uv = shutil.which("uv")
    if uv is None:
        raise RuntimeError("Install uv before setting up Graphify")
    if not PYTHON.exists():
        subprocess.run([uv, "venv", "--python", "3.12", str(ENVIRONMENT)], check=True)  # noqa: S603
    subprocess.run(  # noqa: S603 -- fixed version, isolated project environment
        [uv, "pip", "install", "--python", str(PYTHON), f"graphifyy=={VERSION}"], check=True
    )


def check(root: Path = ROOT) -> dict[str, int]:
    """Reject stale sources, invalid links, missing artifacts, and absolute paths."""
    output = root / "graphify-out"
    manifest = json.loads((output / "source-manifest.json").read_text())
    for relative, expected in manifest["files"].items():
        path = root / relative
        if Path(relative).is_absolute() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"nonportable source path: {relative}")
        if not path.is_file() or digest(path) != expected:
            raise ValueError(f"graph is stale: {relative}; refresh it manually")
    patterns = (
        (root / ".graphifyignore").read_text().splitlines()
        if (root / ".graphifyignore").exists()
        else ["graphify-out/"]
    )
    for directory, subdirs, names in os.walk(root):
        base = Path(directory)
        subdirs[:] = [
            name
            for name in subdirs
            if not any(
                fnmatch.fnmatch((base / name).relative_to(root).as_posix(), pattern.rstrip("/"))
                or ("/" not in pattern.rstrip("/") and fnmatch.fnmatch(name, pattern.rstrip("/")))
                for pattern in patterns
                if pattern and not pattern.startswith("#")
            )
        ]
        for name in names:
            path = base / name
            if path.suffix.lower() in {".py", ".md"}:
                relative = path.relative_to(root).as_posix()
                if relative not in manifest["files"]:
                    raise ValueError(f"new source is not indexed: {relative}")
    for relative, expected in manifest["artifacts"].items():
        artifact = output / relative
        if not artifact.resolve().is_relative_to(output.resolve()):
            raise ValueError("graph artifact escapes its output directory")
        if digest(artifact) != expected:
            raise ValueError(f"graph artifact changed: {relative}; rebuild before publishing")
    graph = json.loads((output / "graph.json").read_text())
    nodes = graph["nodes"]
    ids = {node["id"] for node in nodes}
    if not ids or len(ids) != len(nodes):
        raise ValueError("graph nodes must be nonempty and unique")
    links = graph.get("links", graph.get("edges", []))
    for edge in links:
        if edge["source"] not in ids or edge["target"] not in ids:
            raise ValueError("graph contains a dangling edge")
    for node in nodes:
        source = node.get("source_file")
        if source and (Path(source).is_absolute() or source not in manifest["files"]):
            raise ValueError(f"graph source is outside indexed corpus: {source}")
    return {"nodes": len(nodes), "edges": len(links), "sources": len(manifest["files"])}


def build(force: bool) -> None:
    from graphify.analyze import god_nodes, suggest_questions, surprising_connections
    from graphify.build import build_from_json
    from graphify.cluster import cluster, score_all
    from graphify.detect import detect
    from graphify.diagnostics import diagnose_extraction, format_diagnostic_report
    from graphify.export import to_html, to_json
    from graphify.extract import extract
    from graphify.report import generate

    if importlib.metadata.version("graphifyy") != VERSION:
        raise RuntimeError("Graphify version mismatch; run the setup command")
    excludes = (ROOT / ".graphifyignore").read_text().splitlines()
    detection = detect(ROOT, extra_excludes=excludes)
    documents = {Path(path).relative_to(ROOT).as_posix() for path in detection["files"]["document"]}
    semantic_path = OUTPUT / "semantic.json"
    semantics = json.loads(semantic_path.read_text())
    if set(semantics["source_hashes"]) != documents:
        raise ValueError("document corpus changed; ask the assistant to refresh semantic.json")
    for source, expected in semantics["source_hashes"].items():
        if digest(ROOT / source) != expected:
            raise ValueError(f"semantic extraction is stale: {source}; reread it before refreshing")
    code = [Path(path) for path in detection["files"]["code"]]
    # Sequential parsing avoids spawn/main-module issues and is fast for this repository.
    structural = extract(code, cache_root=ROOT, root=ROOT, parallel=False)
    extraction = {
        "nodes": structural["nodes"] + semantics["nodes"],
        "edges": structural["edges"] + semantics["edges"],
        "hyperedges": semantics.get("hyperedges", []),
    }
    for collection in ("nodes", "edges", "hyperedges"):
        for item in extraction[collection]:
            source = item.get("source_file")
            if source and Path(source).is_absolute():
                item["source_file"] = Path(source).relative_to(ROOT).as_posix()
    diagnostics = diagnose_extraction(extraction, directed=False, root=ROOT)
    print(format_diagnostic_report(diagnostics))
    (OUTPUT / "extraction.json").write_text(json.dumps(extraction, indent=2) + "\n")
    (OUTPUT / "diagnostics.json").write_text(
        json.dumps(
            {key: value for key, value in diagnostics.items() if isinstance(value, (int, bool))},
            indent=2,
        )
        + "\n"
    )
    graph = build_from_json(extraction, root=ROOT, directed=False)
    communities = cluster(graph)
    labels = {}
    for community, members in communities.items():
        files = Counter(
            source
            for node in members
            if isinstance(source := graph.nodes[node].get("source_file"), str) and source
        )
        stem = Path(files.most_common(1)[0][0]).stem if files else "repository"
        labels[community] = stem.removeprefix("test_").replace("_", " ").title() + " Connections"
    if (OUTPUT / "graph.json").exists() and not force:
        old = json.loads((OUTPUT / "graph.json").read_text())
        if graph.number_of_nodes() < len(old["nodes"]):
            raise ValueError("graph would shrink; review removals and rebuild with --force")
    if not to_json(
        graph, communities, str(OUTPUT / "graph.json"), force=force, community_labels=labels
    ):
        raise RuntimeError("Graphify refused the graph export")
    tokens = {
        "input": semantics.get("input_tokens", 0),
        "output": semantics.get("output_tokens", 0),
    }
    report = generate(
        graph,
        communities,
        score_all(graph, communities),
        labels,
        god_nodes(graph)[:5],
        surprising_connections(graph, communities)[:3],
        detection,
        tokens,
        "AI Integration Fabric",
        suggested_questions=suggest_questions(graph, communities, labels),
    )
    report = report.replace(
        "- Token cost: 0 input · 0 output",
        "- Token cost: host semantic usage unavailable; counters are placeholders",
    )
    report += (
        "\n## Integrity notes\n\nThe normalized graph has no dangling endpoints. "
        f"Raw extraction reports {diagnostics.get('dangling_endpoint_edges', 0)} unresolved "
        f"references and {diagnostics.get('undirected_same_endpoint_collapsed_edges', 0)} "
        "potential parallel-edge collapses in the undirected navigation graph. "
        "`extraction.json` preserves the original records; `diagnostics.json` records counts. "
        "This index is not a complete runtime call graph.\n"
    )
    report += (
        "\n## Extraction accounting\n\nSemantic extraction was performed by the assistant. "
        "Host-agent token counts are unavailable; zero counters mean unreported usage, "
        "not zero token consumption. No external model API was called.\n"
    )
    (OUTPUT / "GRAPH_REPORT.md").write_text(report.rstrip() + "\n")
    (OUTPUT / "labels.json").write_text(json.dumps(labels, indent=2) + "\n")
    if not to_html(graph, communities, str(OUTPUT / "graph.html"), community_labels=labels):
        raise RuntimeError("Graphify refused the HTML export")
    files = {
        Path(path).relative_to(ROOT).as_posix(): digest(Path(path))
        for paths in detection["files"].values()
        for path in paths
    }
    files[".graphifyignore"] = digest(ROOT / ".graphifyignore")
    artifacts = {
        name: digest(OUTPUT / name)
        for name in (
            "graph.json",
            "graph.html",
            "GRAPH_REPORT.md",
            "semantic.json",
            "labels.json",
            "extraction.json",
            "diagnostics.json",
        )
    }
    (OUTPUT / "source-manifest.json").write_text(
        json.dumps({"graphify_version": VERSION, "files": files, "artifacts": artifacts}, indent=2)
        + "\n"
    )
    print(json.dumps(check()))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command", choices=["setup", "build", "update", "check", "query", "path", "explain"]
    )
    parser.add_argument("arguments", nargs="*")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    os.environ["GRAPHIFY_OUT"] = "graphify-out"
    if args.command == "setup":
        setup()
    elif args.command == "check":
        print(json.dumps(check()))
    elif sys.executable != str(PYTHON) and Path(sys.executable).parent != PYTHON.parent:
        if not PYTHON.exists():
            raise RuntimeError("Run: uv run python tools/knowledge_graph.py setup")
        subprocess.run([str(PYTHON), str(Path(__file__).resolve()), *sys.argv[1:]], check=True)  # noqa: S603
    elif args.command in {"build", "update"}:
        build(args.force)
    else:
        check()
        subprocess.run(  # noqa: S603 -- fixed module and argument vector, no shell
            [
                str(PYTHON),
                "-m",
                "graphify",
                args.command,
                *args.arguments,
                "--graph",
                str(OUTPUT / "graph.json"),
            ],
            cwd=ROOT,
            check=True,
        )


if __name__ == "__main__":
    main()
