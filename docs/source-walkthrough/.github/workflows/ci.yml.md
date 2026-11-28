# `.github/workflows/ci.yml`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `f66390c58b5b8faa78849968bdcd25410c8818445e4d9700bc8da35cba7d49f3` · 44 source lines.

[Source](../../../../.github/workflows/ci.yml) · [Walkthrough index](../../index.md)

### Line 1

```text
name: verify
```

Set `name` to `verify` in `root`.

### Line 2

```text
on:
```

Begin the `on` configuration group.

### Line 3

```text
  push:
```

Begin the `push` configuration group.

### Line 4

```text
  pull_request:
```

Begin the `pull_request` configuration group.

### Line 5

```text
permissions:
```

Begin the `permissions` configuration group.

### Line 6

```text
  contents: read
```

Set `contents` to `read` in `permissions`.

### Line 7

```text
jobs:
```

Begin the `jobs` configuration group.

### Line 8

```text
  prototype:
```

Begin the `prototype` configuration group.

### Line 9

```text
    runs-on: ubuntu-24.04
```

Set `runs-on` to `ubuntu-24.04` in `prototype`.

### Line 10

```text
    timeout-minutes: 30
```

Set `timeout-minutes` to `30` in `prototype`.

### Line 11

```text
    env:
```

Begin the `env` configuration group.

### Line 12

```text
      FABRIC_INTEGRATION: "1"
```

Set `FABRIC_INTEGRATION` to `"1"` in `env`.

### Line 13

```text
      UV_CACHE_DIR: /tmp/ai-fabric-uv-cache
```

Set `UV_CACHE_DIR` to `/tmp/ai-fabric-uv-cache` in `env`.

### Line 14

```text
    steps:
```

Begin the `steps` configuration group.

### Line 15

```text
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
```

Set `- uses` to `actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4` in `steps`.

### Line 16

```text
      - uses: astral-sh/setup-uv@d0d8abe699bfb85fec6de9f7adb5ae17292296ff # v6
```

Set `- uses` to `astral-sh/setup-uv@d0d8abe699bfb85fec6de9f7adb5ae17292296ff # v6` in `steps`.

### Line 17

```text
        with:
```

Begin the `with` configuration group.

### Line 18

```text
          version: "0.5.28"
```

Set `version` to `"0.5.28"` in `with`.

### Line 19

```text
          python-version: "3.12"
```

Set `python-version` to `"3.12"` in `with`.

### Line 20

```text
          enable-cache: true
```

Set `enable-cache` to `true` in `with`.

### Line 21

```text
      - run: uv sync --locked --all-extras --dev
```

Set `- run` to `uv sync --locked --all-extras --dev` in `with`.

### Line 22

```text
      - run: uv run ruff format --check . && uv run ruff check . && uv run mypy
```

Set `- run` to `uv run ruff format --check . && uv run ruff check . && uv run mypy` in `with`.

### Line 23

```text
      - run: docker compose -f infra/compose.yaml --profile streaming up -d --wait
```

Set `- run` to `docker compose -f infra/compose.yaml --profile streaming up -d --wait` in `with`.

### Line 24

```text
      - run: uv run pytest --cov=ai_fabric --cov-report=term-missing --cov-report=xml --cov-fail-under=85
```

Set `- run` to `uv run pytest --cov=ai_fabric --cov-report=term-missing --cov-report=xml --cov-fail-under=85` in `with`.

### Line 25

```text
      - run: uv run python tools/documentation.py check
```

Set `- run` to `uv run python tools/documentation.py check` in `with`.

### Line 26

```text
      - run: uv run python tools/knowledge_graph.py check
```

Set `- run` to `uv run python tools/knowledge_graph.py check` in `with`.

### Line 27

```text
      - run: uv export --locked --all-extras --no-dev --format requirements-txt --no-hashes --no-emit-project --output-file /tmp/fabric-requirements.txt
```

Set `- run` to `uv export --locked --all-extras --no-dev --format requirements-txt --no-hashes --no-emit-project --output-file /tmp/fabric-requirements.txt` in `with`.

### Line 28

```text
      - run: uv run pip-audit --disable-pip --no-deps -r /tmp/fabric-requirements.txt
```

Set `- run` to `uv run pip-audit --disable-pip --no-deps -r /tmp/fabric-requirements.txt` in `with`.

### Line 29

```text
      - run: uv build
```

Set `- run` to `uv build` in `with`.

### Line 30

```text
      - run: |
```

Set `- run` to `|` in `with`.

### Line 31

```text
          uv venv /tmp/fabric-clean
```

Continue the `with` configuration expression `uv venv /tmp/fabric-clean`.

### Line 32

```text
          uv pip install --python /tmp/fabric-clean/bin/python dist/*.whl
```

Continue the `with` configuration expression `uv pip install --python /tmp/fabric-clean/bin/python dist/*.whl`.

### Line 33

```text
          /tmp/fabric-clean/bin/python - <<'PY'
```

Continue the `with` configuration expression `/tmp/fabric-clean/bin/python - <<'PY'`.

### Line 34

```text
          import importlib.util
```

Continue the `with` configuration expression `import importlib.util`.

### Line 35

```text
          from ai_fabric import FabricClient, FabricConfig
```

Continue the `with` configuration expression `from ai_fabric import FabricClient, FabricConfig`.

### Line 36

```text
          assert importlib.util.find_spec("numpy") is None
```

Continue the `with` configuration expression `assert importlib.util.find_spec("numpy") is None`.

### Line 37

```text
          with FabricClient(FabricConfig(database="default")) as client:
```

Begin the `with FabricClient(FabricConfig(database="default")) as client` configuration group.

### Line 38

```text
              assert client.query("SELECT 1").rows == ((1,),)
```

Continue the `with FabricClient(FabricConfig(database="default")) as client` configuration expression `assert client.query("SELECT 1").rows == ((1,),)`.

### Line 39

```text
          PY
```

Continue the `with FabricClient(FabricConfig(database="default")) as client` configuration expression `PY`.

### Line 40

```text
      - run: uv run fabric init
```

Set `- run` to `uv run fabric init` in `with FabricClient(FabricConfig(database="default")) as client`.

### Line 41

```text
      - run: docker compose -f infra/compose.yaml --profile workflows up --build -d --wait api
```

Set `- run` to `docker compose -f infra/compose.yaml --profile workflows up --build -d --wait api` in `with FabricClient(FabricConfig(database="default")) as client`.

### Line 42

```text
      - run: uv run python tools/verify_workflow.py
```

Set `- run` to `uv run python tools/verify_workflow.py` in `with FabricClient(FabricConfig(database="default")) as client`.

### Line 43

```text
      - if: always()
```

Set `- if` to `always()` in `with FabricClient(FabricConfig(database="default")) as client`.

### Line 44

```text
        run: docker compose -f infra/compose.yaml --profile streaming --profile workflows --profile telemetry down
```

Set `run` to `docker compose -f infra/compose.yaml --profile streaming --profile workflows --profile telemetry down` in `with FabricClient(FabricConfig(database="default")) as client`.
