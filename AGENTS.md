# Project instructions
Use Python 3.12 and uv only. Commit attribution: `Assisted-by: OpenAI Codex`. Neutral product: AI Integration Fabric; package: ai_fabric.
Do not claim successful integrations without real service evidence. Never log credentials,
SQL payloads, document text, or model prompts. Preserve tenant scope at every API boundary.

Commands from repository root:
- Setup: `uv sync --all-extras --dev --locked`
- Services: `docker compose -f infra/compose.yaml up -d --wait`
- Format: `uv run ruff format --check .`
- Lint: `uv run ruff check .`
- Types: `uv run mypy`
- Tests: `uv run pytest`; scoped: `uv run pytest tests/unit/test_core.py`
- Docs: `uv run python tools/documentation.py check`
- Build: `uv build`
Run integrations against isolated local containers only. Do not weaken checks to get green.
Use the real pinned upstream client; optional framework dependencies stay in adapters.
