"""Generate and verify the source walkthrough without importing application code.

Every authored executable/configuration line is retained alongside an explanation.
AST context describes Python operations; config context describes deployment intent.
The manifest binds rendered explanations to exact source bytes and line numbers.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "source-walkthrough"
EXCLUDED_PARTS = {
    ".git",
    ".venv",
    ".uv-cache",
    ".cache",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
    "__pycache__",
    "dist",
    "build",
    "node_modules",
    "artifacts",
    "results",
    ".artifacts",
    ".runtime",
    "htmlcov",
    "source-walkthrough",
    "graphify-out",
}
SUFFIXES = {".py", ".sql", ".sh", ".toml", ".yaml", ".yml", ".json", ".xml"}
FILENAMES = {
    "Dockerfile",
    "Makefile",
    ".python-version",
    ".gitignore",
    ".dockerignore",
    ".graphifyignore",
    "CODEOWNERS",
    "py.typed",
    ".env.example",
    ".gitattributes",
}
MODULE_INTENT = {
    "client": "typed database transport and resource ownership",
    "config": "validated runtime configuration and safe defaults",
    "concurrency": "bounded execution, shutdown, and cancellation",
    "errors": "structured failure classification",
    "types": "public data contracts",
    "models": "public validated records",
    "vector": "tenant-scoped similarity retrieval",
    "features": "point-in-time feature selection",
    "telemetry": "payload-free operation observations",
    "api": "HTTP validation and server-controlled tenant identity",
    "http_limits": "the request-byte boundary before JSON parsing",
    "cli": "explicit command-line workflows",
    "embeddings": "local reproducible document representations",
    "rag": "retrieval evidence and answer citations",
    "streaming": "bounded at-least-once event ingestion",
    "kafka": "broker delivery and replay boundaries",
    "scheduler": "bounded periodic work",
    "langchain": "the pinned LangChain vector-store contract",
    "llamaindex": "the pinned LlamaIndex vector-store contract",
    "documentation": "source-linked explanation generation and drift detection",
}


def digest(data: bytes) -> str:
    """Return a stable content identity for generated-document drift checks."""
    return hashlib.sha256(data).hexdigest()


def sources() -> list[Path]:
    """Discover authored code/config while excluding dependencies and evidence."""
    result: list[Path] = []
    for directory, subdirs, names in os.walk(ROOT):
        subdirs[:] = [name for name in subdirs if name not in EXCLUDED_PARTS]
        for name in names:
            path = Path(directory) / name
            if (
                (path.suffix in SUFFIXES or path.name in FILENAMES)
                and name
                not in {
                    "uv.lock",
                    "package-lock.json",
                    "coverage.json",
                    "coverage.xml",
                    "junit.xml",
                }
                and (not name.startswith(".env") or name == ".env.example")
            ):
                result.append(path)
    return sorted(result)


def expression(node: ast.AST | None) -> str:
    """Describe syntax without executing it or exposing runtime values."""
    if node is None:
        return "no value"
    source = getattr(node, "_fabric_source", None)
    if isinstance(source, str):
        return source.replace("\n", " ")
    return ast.unparse(node).replace("\n", " ")


def python_context(text: str) -> tuple[list[ast.AST], dict[int, str]]:
    """Index source statements and module/class/function docstring locations."""
    tree = ast.parse(text)
    nodes = list(ast.walk(tree))
    # ast.unparse changes f-string quoting across Python patch releases.
    # Located expressions retain their authored spelling on every platform.
    for node in nodes:
        source = ast.get_source_segment(text, node)
        if source is not None:
            node._fabric_source = source
    docstrings: dict[int, str] = {}
    for node in nodes:
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr):
                value = body[0].value
                if isinstance(value, ast.Constant) and isinstance(value.value, str):
                    start = getattr(body[0], "lineno", 0)
                    end = getattr(body[0], "end_lineno", start)
                    for line in range(start, (end or start) + 1):
                        docstrings[line] = getattr(node, "name", "module")
    return nodes, docstrings


def explain_python(line: str, number: int, nodes: list[ast.AST], docstrings: dict[int, str]) -> str:
    """Explain the narrowest relevant Python statement and its surrounding scope."""
    stripped = line.strip()
    if not stripped:
        return "Separate logical steps without changing execution."
    if stripped.startswith("#"):
        return "Record the implementation rationale or boundary: " + stripped.lstrip("# ")
    if number in docstrings:
        return f"Document the purpose and behavior of `{docstrings[number]}`."
    statements = [
        node
        for node in nodes
        if isinstance(node, (ast.stmt, ast.ExceptHandler))
        and getattr(node, "lineno", 0) <= number <= (getattr(node, "end_lineno", 0) or 0)
    ]
    if not statements:
        return "Complete Python expression syntax used by the surrounding operation."
    node = min(
        statements,
        key=lambda value: (
            (getattr(value, "end_lineno", 0) or 0) - getattr(value, "lineno", 0),
            -getattr(value, "col_offset", 0),
        ),
    )
    scope = [
        value
        for value in nodes
        if isinstance(value, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        and value.lineno <= number <= (value.end_lineno or value.lineno)
    ]
    owner = (
        min(scope, key=lambda value: (value.end_lineno or value.lineno) - value.lineno)
        if scope
        else None
    )
    context = f" Within `{owner.name}`." if owner else " At module initialization."
    if getattr(node, "lineno", 0) != number and stripped.startswith((")", "]", "}")):
        return "Close the multi-line expression for the surrounding statement." + context
    if stripped.startswith("@"):
        return (
            "Apply a decorator to register or transform the following definition: `"
            + stripped[1:]
            + "`."
        )
    if isinstance(node, ast.Import):
        return (
            "Load dependencies: `" + ", ".join(alias.name for alias in node.names) + "`." + context
        )
    if isinstance(node, ast.ImportFrom):
        names = ", ".join(alias.name for alias in node.names)
        return f"Import `{names}` from `{'.' * node.level}{node.module or ''}`." + context
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        mode = "asynchronous " if isinstance(node, ast.AsyncFunctionDef) else ""
        return (
            f"Define {mode}`{node.name}({expression(node.args)})` "
            f"with return type `{expression(node.returns)}`."
        )
    if isinstance(node, ast.ClassDef):
        bases = ", ".join(expression(base) for base in node.bases) or "object"
        return f"Define `{node.name}` with base contract `{bases}`."
    if isinstance(node, ast.Assign):
        targets = ", ".join(expression(target) for target in node.targets)
        return f"Set `{targets}` from `{expression(node.value)}`." + context
    if isinstance(node, ast.AnnAssign):
        return (
            f"Declare `{expression(node.target)}` as `{expression(node.annotation)}` "
            f"with `{expression(node.value)}`." + context
        )
    if isinstance(node, ast.AugAssign):
        return (
            f"Update `{expression(node.target)}` using `{type(node.op).__name__}` "
            f"and `{expression(node.value)}`." + context
        )
    if isinstance(node, ast.Return):
        return f"Return `{expression(node.value)}` to the caller." + context
    if isinstance(node, ast.Raise):
        return (
            f"Stop this path with `{expression(node.exc)}`; "
            "preserve the failure rather than reporting success." + context
        )
    if isinstance(node, ast.Assert):
        return f"Require `{expression(node.test)}`; a false result fails this assertion." + context
    if isinstance(node, ast.If):
        return f"Select the branch using `{expression(node.test)}`." + context
    if isinstance(node, (ast.For, ast.AsyncFor)):
        return f"Process each `{expression(node.target)}` from `{expression(node.iter)}`." + context
    if isinstance(node, ast.While):
        return f"Continue only while `{expression(node.test)}` remains true." + context
    if isinstance(node, (ast.With, ast.AsyncWith)):
        managers = ", ".join(expression(item.context_expr) for item in node.items)
        return f"Enter resource context `{managers}` and run its cleanup on exit." + context
    if isinstance(node, ast.Try):
        return "Enter a protected operation with explicit exception or cleanup handling." + context
    if isinstance(node, ast.ExceptHandler):
        return f"Handle `{expression(node.type)}` failures in the bounded recovery path." + context
    if isinstance(node, ast.Expr):
        return (
            f"Evaluate `{expression(node.value)}` for its documented operation or side effect."
            + context
        )
    if isinstance(node, ast.Delete):
        return "Remove the named reference or container member explicitly." + context
    if isinstance(node, ast.Break):
        return "Stop this loop when its completion or bound has been reached." + context
    if isinstance(node, ast.Continue):
        return "Move to the next loop item without running the remaining body." + context
    if isinstance(node, ast.Pass):
        return (
            "Leave this intentionally empty definition or branch without additional behavior."
            + context
        )
    return f"Complete `{type(node).__name__}` syntax in the surrounding operation." + context


def explain_config(path: Path, line: str, context: str) -> tuple[str, str]:
    """Explain configuration in terms of the owning file and active section/key."""
    stripped = line.strip()
    if not stripped:
        return "Separate configuration groups without changing their values.", context
    if stripped.startswith(("#", "--")):
        return "Document configuration intent: " + stripped.lstrip("#- "), context
    if path.suffix == ".toml":
        if stripped.startswith("["):
            return f"Select the `{stripped.strip('[]')}` configuration table.", stripped.strip("[]")
        if "=" in stripped:
            key, _, value = stripped.partition("=")
            return f"Set `{key.strip()}` to `{value.strip()}` in `{context or 'root'}`.", context
    if path.suffix in {".yaml", ".yml"}:
        if ":" in stripped:
            key, _, value = stripped.partition(":")
            if value.strip():
                return (
                    f"Set `{key.strip()}` to `{value.strip()}` in `{context or 'root'}`.",
                    context,
                )
            return f"Begin the `{key.strip()}` configuration group.", key.strip()
        if stripped.startswith("-"):
            return f"Add `{stripped[1:].strip()}` to the active `{context}` sequence.", context
    if path.suffix == ".sql":
        return (
            f"Execute database syntax `{stripped}`; "
            "surrounding statements identify the affected resource.",
            context,
        )
    if path.suffix == ".xml":
        match = re.fullmatch(r"<([\w.-]+)>(.*?)</\1>", stripped)
        if match:
            return f"Set XML option `{match[1]}` to `{match[2]}`.", context
        return f"Define XML configuration structure `{stripped}` for this service.", context
    if path.suffix == ".json":
        if ":" in stripped:
            key, _, value = stripped.partition(":")
            return (
                f"Encode field `{key.strip().strip(chr(34))}` as "
                f"`{value.strip().rstrip(',')}` in the integration payload.",
                context,
            )
        return "Complete the JSON array/object structure consumed by the integration.", context
    if path.name in {".gitignore", ".dockerignore", ".graphifyignore"}:
        owner = {
            ".gitignore": "version control",
            ".dockerignore": "the container build context",
            ".graphifyignore": "the Graphify corpus",
        }[path.name]
        return f"Exclude paths matching `{stripped}` from {owner}.", context
    if path.name == ".python-version":
        return f"Select Python `{stripped}` for the project environment.", context
    if path.name == "CODEOWNERS":
        return f"Assign review ownership using the GitHub rule `{stripped}`.", context
    if path.name == "Dockerfile":
        instruction, _, arguments = stripped.partition(" ")
        return f"Apply container build instruction `{instruction}` with `{arguments}`.", context
    if path.suffix == ".sh" or path.name == "Makefile":
        return (
            f"Run workflow step `{stripped}`; failures remain visible to the caller.",
            context,
        )
    return f"Continue the `{context or path.name}` configuration expression `{stripped}`.", context


def render(path: Path) -> tuple[str, dict[str, object]]:
    """Render source and explanations without altering the source itself."""
    data = path.read_bytes()
    text = data.decode("utf-8")
    relative = path.relative_to(ROOT).as_posix()
    sha = digest(data)
    intent = MODULE_INTENT.get(path.stem, "the behavior defined by this source file")
    lines = text.splitlines()
    title = f"# `{relative}`\n\nGenerated; edit the source or generator, then regenerate.\n\n"
    title += f"Purpose: {intent}.\n\nSHA-256: `{sha}` · {len(lines)} source lines.\n\n"
    depth = len(Path(relative).parts)
    title += (
        f"[Source]({'../' * (depth + 1)}{relative}) · "
        f"[Walkthrough index]({'../' * (depth - 1)}index.md)\n\n"
    )
    rendered = [title]
    nodes, docstrings = python_context(text) if path.suffix == ".py" else ([], {})
    context = ""
    for number, line in enumerate(lines, 1):
        if path.suffix == ".py":
            explanation = explain_python(line, number, nodes, docstrings)
        else:
            explanation, context = explain_config(path, line, context)
        explanation = explanation.replace("[", "&#91;").replace("]", "&#93;")
        rendered.append(f"### Line {number}\n\n")
        fence = "`" * max(3, max((len(value) for value in re.findall(r"`+", line)), default=0) + 1)
        rendered.append(f"{fence}text\n{line}\n{fence}\n\n{explanation}\n\n")
    return "".join(rendered).rstrip() + "\n", {
        "source": relative,
        "sha256": sha,
        "lines": len(lines),
    }


def expected() -> dict[Path, str]:
    """Build the complete deterministic generated artifact set in memory."""
    artifacts: dict[Path, str] = {}
    manifest: list[dict[str, object]] = []
    index = [
        "# Source walkthrough\n\n"
        "Generated explanations of every authored executable/configuration line.\n\n"
    ]
    index.append(
        "Source hashes and exact line counts bind these pages to the implementation. "
        "Blank lines and delimiters are included. Dependencies, model weights, lockfiles, "
        "runtime evidence, and Markdown prose are excluded.\n\n"
    )
    index.append(
        "The automated explanation names syntax, scope, and values. Read it alongside "
        "the architecture and API guides for design rationale; it does not replace "
        "review or prove correctness.\n\n"
    )
    index.append(
        "Regenerate with `python tools/documentation.py generate`; "
        "verify with `python tools/documentation.py check`.\n\n"
    )
    for path in sources():
        content, record = render(path)
        target = OUTPUT / (str(record["source"]) + ".md")
        artifacts[target] = content
        manifest.append(record)
        index.append(
            f"- [`{record['source']}`]({record['source']}.md) — {record['lines']} lines.\n"
        )
    artifacts[OUTPUT / "index.md"] = "".join(index).rstrip() + "\n"
    artifacts[OUTPUT / "manifest.json"] = (
        json.dumps({"format": 1, "files": manifest}, indent=2) + "\n"
    )
    return artifacts


def check_links() -> list[str]:
    """Check repository-local Markdown destinations, excluding fenced examples."""
    failures: list[str] = []
    for path in ROOT.rglob("*.md"):
        if set(path.relative_to(ROOT).parts) & (EXCLUDED_PARTS - {"source-walkthrough"}):
            continue
        text = re.sub(r"(?ms)^(`{3,}|~{3,}).*?^\1\s*$", "", path.read_text())
        for raw in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", text):
            target = raw.split(' "', 1)[0].strip("<>")
            if not target or target.startswith(("http:", "https:", "mailto:", "#")):
                continue
            destination = unquote(target.split("#", 1)[0])
            if destination and not (path.parent / destination).exists():
                failures.append(f"{path.relative_to(ROOT)}: missing link {destination}")
    return failures


def main() -> int:
    """Generate owned outputs, or fail when source coverage/docs links drift."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("generate", "check"))
    args = parser.parse_args()
    artifacts = expected()
    if args.action == "generate":
        # Remove only pages previously owned by this generator, never unknown files.
        for path in OUTPUT.rglob("*.md"):
            if path not in artifacts:
                with path.open(encoding="utf-8") as stream:
                    header = stream.read(300)
                if "\n\nGenerated; edit the source or generator, then regenerate.\n" in header:
                    path.unlink()
        for path, content in artifacts.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        print(f"Generated {len(artifacts) - 2} source walkthroughs.")
        return 0
    failures = [
        f"stale or missing: {path.relative_to(ROOT)}"
        for path, content in artifacts.items()
        if not path.exists() or path.read_text(encoding="utf-8") != content
    ]
    actual = {path for path in OUTPUT.rglob("*") if path.is_file()} if OUTPUT.exists() else set()
    failures.extend(
        f"orphaned walkthrough: {path.relative_to(ROOT)}"
        for path in sorted(actual - artifacts.keys())
    )
    failures.extend(check_links())
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"Documentation verified: {len(artifacts) - 2} source files and local Markdown links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
