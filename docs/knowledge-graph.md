# Repository knowledge graph

Graphify maps authored source, tests, examples, infrastructure, and canonical documentation.
The local `graphify-out/graph.json`, `graphify-out/GRAPH_REPORT.md`, and
`graphify-out/graph.html` are navigation indexes. The entire `graphify-out/` directory is
ignored by Git and is not published to GitHub. Existing local files are retained. Confirm conclusions
against their cited source; extracted or inferred relationships never grant authority.
Open the HTML locally, or serve the repository on loopback. The visualization loads its pinned,
integrity-checked vis-network JavaScript asset from unpkg; that asset requires network access.

## Isolated setup

```sh
uv run python tools/knowledge_graph.py setup
```

This installs `graphifyy==0.9.109` into `.runtime/graphify-venv`, separate from the application
and any existing global/Conda Graphify installation. The project already has the Codex skill;
setup does not overwrite that skill, global configuration, or Git hooks. The official package
is `graphifyy` (double y); its CLI is named `graphify`.

## Manual navigation and refresh

A fresh clone has no graph artifacts or semantic snapshot. Ask the assistant to read the
canonical documents completely and create `graphify-out/semantic.json` with extracted nodes,
edges, coverage, and source hashes, then run `build`. Setup alone installs the tool; it does
not create the semantic snapshot. Until a local graph exists, navigate source directly.

```sh
uv run python tools/knowledge_graph.py check
uv run python tools/knowledge_graph.py query "FabricClient"
uv run python tools/knowledge_graph.py path "FabricClient" "FabricConfig"
uv run python tools/knowledge_graph.py explain "FabricClient"
uv run python tools/knowledge_graph.py update
```

`build` and `update` rerun local AST extraction and combine it with the reviewed semantic
snapshot. Source hashes reject stale documents, changed artifacts, and invalid graph links.
If an intentional deletion reduces node count, review the removed sources and use `build --force`.
`source-manifest.json` records portable source/artifact hashes; semantic metadata records the
full document coverage and source hashes. Caches and interpreter-specific paths remain untracked.

When a canonical document changes, ask the assistant to read changed documents completely and
refresh the corresponding nodes, edges, coverage, and hashes in `graphify-out/semantic.json`.
Do not merely update a hash to silence the stale-document check. New documents must also be
included. Then run `build` again. Deletions require removing their semantic records explicitly.
For code changes with unchanged documents, `update` performs a local rebuild without a model.
Initial semantic extraction uses the assistant; no external model API or paid service is required.
Host-agent token usage is unavailable, so zero token counters are explicitly marked as unreported.

## Corpus and interpretation

`.graphifyignore` excludes dependencies, runtime/cache directories, benchmark results, generated
source walkthroughs, lockfiles, and graph outputs. These exclusions prevent duplicate knowledge
and recursive indexes. The source-walkthrough generator separately excludes `graphify-out`.

The default undirected Graphify navigation graph groups communities and records confidence
labels. Raw extractor references can remain unresolved, and multiple relationships on one
node pair can collapse during normalization. Local `graphify-out/extraction.json`
and `graphify-out/diagnostics.json` retain that evidence. The normalized
graph is checked for missing endpoints; it is not a complete runtime call graph or proof
of behavior. Corpus files such as `pyproject.toml` may yield no modeled symbols.

## Verification

```sh
uv run python tools/knowledge_graph.py check
uv run python tools/documentation.py generate
uv run python tools/documentation.py check
uv run pytest tests/unit/test_knowledge_graph.py
```

The graph checker requires only Python's standard library. Run freshness and artifact
checks locally; CI has no local graph artifacts and instead exercises the checker's isolated
fixtures in the normal test suite. Graph updates remain an explicit local action. Runtime
SDK/API behavior is unchanged by this setup.
