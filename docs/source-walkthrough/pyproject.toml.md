# `pyproject.toml`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `b237f5a58cc7ea137c0c58d8b2182e11ea5272c358c0ebc396876637f4a61bac` · 64 source lines.

[Source](../../pyproject.toml) · [Walkthrough index](index.md)

### Line 1

```text
[build-system]
```

Select the `build-system` configuration table.

### Line 2

```text
requires = ["hatchling>=1.27,<2"]
```

Set `requires` to `&#91;"hatchling>=1.27,<2"&#93;` in `build-system`.

### Line 3

```text
build-backend = "hatchling.build"
```

Set `build-backend` to `"hatchling.build"` in `build-system`.

### Line 4

```text

```

Separate configuration groups without changing their values.

### Line 5

```text
[project]
```

Select the `project` configuration table.

### Line 6

```text
name = "ai-integration-fabric"
```

Set `name` to `"ai-integration-fabric"` in `project`.

### Line 7

```text
version = "0.1.0"
```

Set `version` to `"0.1.0"` in `project`.

### Line 8

```text
description = "Typed analytical ingestion, retrieval, and point-in-time feature workflows"
```

Set `description` to `"Typed analytical ingestion, retrieval, and point-in-time feature workflows"` in `project`.

### Line 9

```text
readme = "README.md"
```

Set `readme` to `"README.md"` in `project`.

### Line 10

```text
requires-python = ">=3.12,<3.13"
```

Set `requires-python` to `">=3.12,<3.13"` in `project`.

### Line 11

```text
license = "Apache-2.0"
```

Set `license` to `"Apache-2.0"` in `project`.

### Line 12

```text
dependencies = ["clickhouse-connect>=0.9,<1", "pydantic>=2.11,<3", "numpy>=2,<3", "opentelemetry-api>=1.30,<2"]
```

Set `dependencies` to `&#91;"clickhouse-connect>=0.9,<1", "pydantic>=2.11,<3", "numpy>=2,<3", "opentelemetry-api>=1.30,<2"&#93;` in `project`.

### Line 13

```text

```

Separate configuration groups without changing their values.

### Line 14

```text
[project.optional-dependencies]
```

Select the `project.optional-dependencies` configuration table.

### Line 15

```text
data = ["pandas>=2.2,<3", "pyarrow>=19,<24"]
```

Set `data` to `&#91;"pandas>=2.2,<3", "pyarrow>=19,<24"&#93;` in `project.optional-dependencies`.

### Line 16

```text
adapters = ["langchain-core>=1,<2", "llama-index-core>=0.14,<0.15"]
```

Set `adapters` to `&#91;"langchain-core>=1,<2", "llama-index-core>=0.14,<0.15"&#93;` in `project.optional-dependencies`.

### Line 17

```text
api = ["fastapi>=0.115,<1", "uvicorn>=0.34,<1", "httpx>=0.28,<1"]
```

Set `api` to `&#91;"fastapi>=0.115,<1", "uvicorn>=0.34,<1", "httpx>=0.28,<1"&#93;` in `project.optional-dependencies`.

### Line 18

```text
streaming = ["confluent-kafka>=2.8,<3"]
```

Set `streaming` to `&#91;"confluent-kafka>=2.8,<3"&#93;` in `project.optional-dependencies`.

### Line 19

```text
embeddings = ["fastembed>=0.9.1,<0.10", "huggingface-hub>=1,<2"]
```

Set `embeddings` to `&#91;"fastembed>=0.9.1,<0.10", "huggingface-hub>=1,<2"&#93;` in `project.optional-dependencies`.

### Line 20

```text
telemetry = ["opentelemetry-sdk>=1.30,<2", "opentelemetry-exporter-otlp-proto-http>=1.30,<2"]
```

Set `telemetry` to `&#91;"opentelemetry-sdk>=1.30,<2", "opentelemetry-exporter-otlp-proto-http>=1.30,<2"&#93;` in `project.optional-dependencies`.

### Line 21

```text

```

Separate configuration groups without changing their values.

### Line 22

```text
[dependency-groups]
```

Select the `dependency-groups` configuration table.

### Line 23

```text
dev = ["pytest>=8,<10", "pytest-asyncio>=1,<2", "pytest-cov>=6,<8", "ruff>=0.11,<1", "mypy>=1.15,<2", "pip-audit>=2.9,<3", "build>=1.2,<2", "pandas-stubs>=2.2,<3"]
```

Set `dev` to `&#91;"pytest>=8,<10", "pytest-asyncio>=1,<2", "pytest-cov>=6,<8", "ruff>=0.11,<1", "mypy>=1.15,<2", "pip-audit>=2.9,<3", "build>=1.2,<2", "pandas-stubs>=2.2,<3"&#93;` in `dependency-groups`.

### Line 24

```text

```

Separate configuration groups without changing their values.

### Line 25

```text
[project.scripts]
```

Select the `project.scripts` configuration table.

### Line 26

```text
fabric = "ai_fabric.cli:main"
```

Set `fabric` to `"ai_fabric.cli:main"` in `project.scripts`.

### Line 27

```text

```

Separate configuration groups without changing their values.

### Line 28

```text
[tool.hatch.build.targets.wheel]
```

Select the `tool.hatch.build.targets.wheel` configuration table.

### Line 29

```text
packages = ["src/ai_fabric"]
```

Set `packages` to `&#91;"src/ai_fabric"&#93;` in `tool.hatch.build.targets.wheel`.

### Line 30

```text

```

Separate configuration groups without changing their values.

### Line 31

```text
[tool.ruff]
```

Select the `tool.ruff` configuration table.

### Line 32

```text
line-length = 100
```

Set `line-length` to `100` in `tool.ruff`.

### Line 33

```text
target-version = "py312"
```

Set `target-version` to `"py312"` in `tool.ruff`.

### Line 34

```text

```

Separate configuration groups without changing their values.

### Line 35

```text
[tool.ruff.lint]
```

Select the `tool.ruff.lint` configuration table.

### Line 36

```text
select = ["E", "F", "I", "UP", "B", "S"]
```

Set `select` to `&#91;"E", "F", "I", "UP", "B", "S"&#93;` in `tool.ruff.lint`.

### Line 37

```text
ignore = ["S101"]
```

Set `ignore` to `&#91;"S101"&#93;` in `tool.ruff.lint`.

### Line 38

```text

```

Separate configuration groups without changing their values.

### Line 39

```text
[tool.ruff.lint.per-file-ignores]
```

Select the `tool.ruff.lint.per-file-ignores` configuration table.

### Line 40

```text
"tests/**" = ["S105", "S106", "S311"]
```

Set `"tests/**"` to `&#91;"S105", "S106", "S311"&#93;` in `tool.ruff.lint.per-file-ignores`.

### Line 41

```text
"examples/**" = ["S105", "S106"]
```

Set `"examples/**"` to `&#91;"S105", "S106"&#93;` in `tool.ruff.lint.per-file-ignores`.

### Line 42

```text

```

Separate configuration groups without changing their values.

### Line 43

```text
[tool.mypy]
```

Select the `tool.mypy` configuration table.

### Line 44

```text
python_version = "3.12"
```

Set `python_version` to `"3.12"` in `tool.mypy`.

### Line 45

```text
strict = true
```

Set `strict` to `true` in `tool.mypy`.

### Line 46

```text
files = ["src/ai_fabric"]
```

Set `files` to `&#91;"src/ai_fabric"&#93;` in `tool.mypy`.

### Line 47

```text

```

Separate configuration groups without changing their values.

### Line 48

```text
[[tool.mypy.overrides]]
```

Select the `tool.mypy.overrides` configuration table.

### Line 49

```text
module = ["clickhouse_connect.*", "pyarrow.*", "confluent_kafka.*", "fastembed.*"]
```

Set `module` to `&#91;"clickhouse_connect.*", "pyarrow.*", "confluent_kafka.*", "fastembed.*"&#93;` in `tool.mypy.overrides`.

### Line 50

```text
ignore_missing_imports = true
```

Set `ignore_missing_imports` to `true` in `tool.mypy.overrides`.

### Line 51

```text

```

Separate configuration groups without changing their values.

### Line 52

```text
[tool.pytest.ini_options]
```

Select the `tool.pytest.ini_options` configuration table.

### Line 53

```text
asyncio_mode = "auto"
```

Set `asyncio_mode` to `"auto"` in `tool.pytest.ini_options`.

### Line 54

```text
asyncio_default_fixture_loop_scope = "function"
```

Set `asyncio_default_fixture_loop_scope` to `"function"` in `tool.pytest.ini_options`.

### Line 55

```text
addopts = "--import-mode=importlib"
```

Set `addopts` to `"--import-mode=importlib"` in `tool.pytest.ini_options`.

### Line 56

```text
markers = ["integration: requires local database", "services: requires optional running services", "model: requires downloaded embedding model"]
```

Set `markers` to `&#91;"integration: requires local database", "services: requires optional running services", "model: requires downloaded embedding model"&#93;` in `tool.pytest.ini_options`.

### Line 57

```text
testpaths = ["tests"]
```

Set `testpaths` to `&#91;"tests"&#93;` in `tool.pytest.ini_options`.

### Line 58

```text

```

Separate configuration groups without changing their values.

### Line 59

```text
[tool.coverage.run]
```

Select the `tool.coverage.run` configuration table.

### Line 60

```text
branch = true
```

Set `branch` to `true` in `tool.coverage.run`.

### Line 61

```text
source = ["ai_fabric"]
```

Set `source` to `&#91;"ai_fabric"&#93;` in `tool.coverage.run`.

### Line 62

```text

```

Separate configuration groups without changing their values.

### Line 63

```text
[tool.coverage.report]
```

Select the `tool.coverage.report` configuration table.

### Line 64

```text
show_missing = true
```

Set `show_missing` to `true` in `tool.coverage.report`.
