# Contributing

Read [AGENTS.md](AGENTS.md), the [architecture](docs/architecture.md), and [API contracts](docs/api.md). Use Python 3.12 and uv with the committed lockfile. Keep changes scoped and explain the problem, behavior, compatibility impact, and evidence.

Run the [verification commands](docs/testing.md), add tests for changed behavior, and update the explanatory docs. Regenerate the source walkthrough using `uv run python tools/documentation.py generate`, then run its check. The walkthrough stays local and is ignored by Git; do not commit it. Never hand-edit generated walkthrough pages or the lockfile.

Use isolated local services and synthetic data. Never commit credentials, private datasets, model weights, environment files, or raw payload-bearing runtime logs. Follow [SECURITY.md](SECURITY.md) for vulnerabilities.

Document both successful and failed checks. Mocked tests do not validate external services; skipped tests are not passes. Performance claims require declared fixtures, raw measurements, comparable baselines and exact reproduction commands.

Keep optional integrations isolated and verify their pinned public interfaces. New dependencies require a purpose, compatibility and license review, lockfile update, and relevant checks. Do not add paid services, publish releases, deploy production, or rewrite shared Git history as a side effect of a contribution.
