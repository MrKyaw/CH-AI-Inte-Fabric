# `tools/documentation.py`

Generated; edit the source or generator, then regenerate.

Purpose: source-linked explanation generation and drift detection.

SHA-256: `729cf85621a7535432fadf9c0b96f3da9916b560e81cd9ecdb9b5ec21d3c4e23` · 447 source lines.

[Source](../../../tools/documentation.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Generate and verify the source walkthrough without importing application code.
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
Every authored executable/configuration line is retained alongside an explanation.
```

Document the purpose and behavior of `module`.

### Line 4

```text
AST context describes Python operations; config context describes deployment intent.
```

Document the purpose and behavior of `module`.

### Line 5

```text
The manifest binds rendered explanations to exact source bytes and line numbers.
```

Document the purpose and behavior of `module`.

### Line 6

```text
"""
```

Document the purpose and behavior of `module`.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text
from __future__ import annotations
```

Import `annotations` from `__future__`. At module initialization.

### Line 9

```text

```

Separate logical steps without changing execution.

### Line 10

```text
import argparse
```

Load dependencies: `argparse`. At module initialization.

### Line 11

```text
import ast
```

Load dependencies: `ast`. At module initialization.

### Line 12

```text
import hashlib
```

Load dependencies: `hashlib`. At module initialization.

### Line 13

```text
import json
```

Load dependencies: `json`. At module initialization.

### Line 14

```text
import os
```

Load dependencies: `os`. At module initialization.

### Line 15

```text
import re
```

Load dependencies: `re`. At module initialization.

### Line 16

```text
import sys
```

Load dependencies: `sys`. At module initialization.

### Line 17

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 18

```text
from urllib.parse import unquote
```

Import `unquote` from `urllib.parse`. At module initialization.

### Line 19

```text

```

Separate logical steps without changing execution.

### Line 20

```text
ROOT = Path(__file__).resolve().parents[1]
```

Set `ROOT` from `Path(__file__).resolve().parents&#91;1&#93;`. At module initialization.

### Line 21

```text
OUTPUT = ROOT / "docs" / "source-walkthrough"
```

Set `OUTPUT` from `ROOT / "docs" / "source-walkthrough"`. At module initialization.

### Line 22

```text
EXCLUDED_PARTS = {
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 23

```text
    ".git",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 24

```text
    ".venv",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 25

```text
    ".uv-cache",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 26

```text
    ".cache",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 27

```text
    ".pytest_cache",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 28

```text
    ".ruff_cache",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 29

```text
    ".mypy_cache",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 30

```text
    "__pycache__",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 31

```text
    "dist",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 32

```text
    "build",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 33

```text
    "node_modules",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 34

```text
    "artifacts",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 35

```text
    "results",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 36

```text
    ".artifacts",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 37

```text
    ".runtime",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 38

```text
    "htmlcov",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 39

```text
    "source-walkthrough",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 40

```text
    "graphify-out",
```

Set `EXCLUDED_PARTS` from `{     ".git",     ".venv",     ".uv-cache",     ".cache",     ".pytest_cache",     ".ruff_cache",     ".mypy_cache",     "__pycache__",     "dist",     "build",     "node_modules",     "artifacts",     "results",     ".artifacts",     ".runtime",     "htmlcov",     "source-walkthrough",     "graphify-out", }`. At module initialization.

### Line 41

```text
}
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 42

```text
SUFFIXES = {".py", ".sql", ".sh", ".toml", ".yaml", ".yml", ".json", ".xml"}
```

Set `SUFFIXES` from `{".py", ".sql", ".sh", ".toml", ".yaml", ".yml", ".json", ".xml"}`. At module initialization.

### Line 43

```text
FILENAMES = {
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 44

```text
    "Dockerfile",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 45

```text
    "Makefile",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 46

```text
    ".python-version",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 47

```text
    ".gitignore",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 48

```text
    ".dockerignore",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 49

```text
    ".graphifyignore",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 50

```text
    "CODEOWNERS",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 51

```text
    "py.typed",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 52

```text
    ".env.example",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 53

```text
    ".gitattributes",
```

Set `FILENAMES` from `{     "Dockerfile",     "Makefile",     ".python-version",     ".gitignore",     ".dockerignore",     ".graphifyignore",     "CODEOWNERS",     "py.typed",     ".env.example",     ".gitattributes", }`. At module initialization.

### Line 54

```text
}
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 55

```text
MODULE_INTENT = {
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 56

```text
    "client": "typed database transport and resource ownership",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 57

```text
    "config": "validated runtime configuration and safe defaults",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 58

```text
    "concurrency": "bounded execution, shutdown, and cancellation",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 59

```text
    "errors": "structured failure classification",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 60

```text
    "types": "public data contracts",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 61

```text
    "models": "public validated records",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 62

```text
    "vector": "tenant-scoped similarity retrieval",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 63

```text
    "features": "point-in-time feature selection",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 64

```text
    "telemetry": "payload-free operation observations",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 65

```text
    "api": "HTTP validation and server-controlled tenant identity",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 66

```text
    "http_limits": "the request-byte boundary before JSON parsing",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 67

```text
    "cli": "explicit command-line workflows",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 68

```text
    "embeddings": "local reproducible document representations",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 69

```text
    "rag": "retrieval evidence and answer citations",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 70

```text
    "streaming": "bounded at-least-once event ingestion",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 71

```text
    "kafka": "broker delivery and replay boundaries",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 72

```text
    "scheduler": "bounded periodic work",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 73

```text
    "langchain": "the pinned LangChain vector-store contract",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 74

```text
    "llamaindex": "the pinned LlamaIndex vector-store contract",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 75

```text
    "documentation": "source-linked explanation generation and drift detection",
```

Set `MODULE_INTENT` from `{     "client": "typed database transport and resource ownership",     "config": "validated runtime configuration and safe defaults",     "concurrency": "bounded execution, shutdown, and cancellation",     "errors": "structured failure classification",     "types": "public data contracts",     "models": "public validated records",     "vector": "tenant-scoped similarity retrieval",     "features": "point-in-time feature selection",     "telemetry": "payload-free operation observations",     "api": "HTTP validation and server-controlled tenant identity",     "http_limits": "the request-byte boundary before JSON parsing",     "cli": "explicit command-line workflows",     "embeddings": "local reproducible document representations",     "rag": "retrieval evidence and answer citations",     "streaming": "bounded at-least-once event ingestion",     "kafka": "broker delivery and replay boundaries",     "scheduler": "bounded periodic work",     "langchain": "the pinned LangChain vector-store contract",     "llamaindex": "the pinned LlamaIndex vector-store contract",     "documentation": "source-linked explanation generation and drift detection", }`. At module initialization.

### Line 76

```text
}
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 77

```text

```

Separate logical steps without changing execution.

### Line 78

```text

```

Separate logical steps without changing execution.

### Line 79

```text
def digest(data: bytes) -> str:
```

Define `digest(data: bytes)` with return type `str`.

### Line 80

```text
    """Return a stable content identity for generated-document drift checks."""
```

Document the purpose and behavior of `digest`.

### Line 81

```text
    return hashlib.sha256(data).hexdigest()
```

Return `hashlib.sha256(data).hexdigest()` to the caller. Within `digest`.

### Line 82

```text

```

Separate logical steps without changing execution.

### Line 83

```text

```

Separate logical steps without changing execution.

### Line 84

```text
def sources() -> list[Path]:
```

Define `sources()` with return type `list&#91;Path&#93;`.

### Line 85

```text
    """Discover authored code/config while excluding dependencies and evidence."""
```

Document the purpose and behavior of `sources`.

### Line 86

```text
    result: list[Path] = []
```

Declare `result` as `list&#91;Path&#93;` with `&#91;&#93;`. Within `sources`.

### Line 87

```text
    for directory, subdirs, names in os.walk(ROOT):
```

Process each `directory, subdirs, names` from `os.walk(ROOT)`. Within `sources`.

### Line 88

```text
        subdirs[:] = [name for name in subdirs if name not in EXCLUDED_PARTS]
```

Set `subdirs&#91;:&#93;` from `&#91;name for name in subdirs if name not in EXCLUDED_PARTS&#93;`. Within `sources`.

### Line 89

```text
        for name in names:
```

Process each `name` from `names`. Within `sources`.

### Line 90

```text
            path = Path(directory) / name
```

Set `path` from `Path(directory) / name`. Within `sources`.

### Line 91

```text
            if (
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 92

```text
                (path.suffix in SUFFIXES or path.name in FILENAMES)
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 93

```text
                and name
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 94

```text
                not in {
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 95

```text
                    "uv.lock",
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 96

```text
                    "package-lock.json",
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 97

```text
                    "coverage.json",
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 98

```text
                    "coverage.xml",
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 99

```text
                    "junit.xml",
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 100

```text
                }
```

Close the multi-line expression for the surrounding statement. Within `sources`.

### Line 101

```text
                and (not name.startswith(".env") or name == ".env.example")
```

Select the branch using `(path.suffix in SUFFIXES or path.name in FILENAMES)                 and name                 not in {                     "uv.lock",                     "package-lock.json",                     "coverage.json",                     "coverage.xml",                     "junit.xml",                 }                 and (not name.startswith(".env") or name == ".env.example")`. Within `sources`.

### Line 102

```text
            ):
```

Close the multi-line expression for the surrounding statement. Within `sources`.

### Line 103

```text
                result.append(path)
```

Evaluate `result.append(path)` for its documented operation or side effect. Within `sources`.

### Line 104

```text
    return sorted(result)
```

Return `sorted(result)` to the caller. Within `sources`.

### Line 105

```text

```

Separate logical steps without changing execution.

### Line 106

```text

```

Separate logical steps without changing execution.

### Line 107

```text
def expression(node: ast.AST | None) -> str:
```

Define `expression(node: ast.AST | None)` with return type `str`.

### Line 108

```text
    """Describe syntax without executing it or exposing runtime values."""
```

Document the purpose and behavior of `expression`.

### Line 109

```text
    if node is None:
```

Select the branch using `node is None`. Within `expression`.

### Line 110

```text
        return "no value"
```

Return `"no value"` to the caller. Within `expression`.

### Line 111

```text
    source = getattr(node, "_fabric_source", None)
```

Set `source` from `getattr(node, "_fabric_source", None)`. Within `expression`.

### Line 112

```text
    if isinstance(source, str):
```

Select the branch using `isinstance(source, str)`. Within `expression`.

### Line 113

```text
        return source.replace("\n", " ")
```

Return `source.replace("\n", " ")` to the caller. Within `expression`.

### Line 114

```text
    return ast.unparse(node).replace("\n", " ")
```

Return `ast.unparse(node).replace("\n", " ")` to the caller. Within `expression`.

### Line 115

```text

```

Separate logical steps without changing execution.

### Line 116

```text

```

Separate logical steps without changing execution.

### Line 117

```text
def python_context(text: str) -> tuple[list[ast.AST], dict[int, str]]:
```

Define `python_context(text: str)` with return type `tuple&#91;list&#91;ast.AST&#93;, dict&#91;int, str&#93;&#93;`.

### Line 118

```text
    """Index source statements and module/class/function docstring locations."""
```

Document the purpose and behavior of `python_context`.

### Line 119

```text
    tree = ast.parse(text)
```

Set `tree` from `ast.parse(text)`. Within `python_context`.

### Line 120

```text
    nodes = list(ast.walk(tree))
```

Set `nodes` from `list(ast.walk(tree))`. Within `python_context`.

### Line 121

```text
    # ast.unparse changes f-string quoting across Python patch releases.
```

Record the implementation rationale or boundary: ast.unparse changes f-string quoting across Python patch releases.

### Line 122

```text
    # Located expressions retain their authored spelling on every platform.
```

Record the implementation rationale or boundary: Located expressions retain their authored spelling on every platform.

### Line 123

```text
    for node in nodes:
```

Process each `node` from `nodes`. Within `python_context`.

### Line 124

```text
        source = ast.get_source_segment(text, node)
```

Set `source` from `ast.get_source_segment(text, node)`. Within `python_context`.

### Line 125

```text
        if source is not None:
```

Select the branch using `source is not None`. Within `python_context`.

### Line 126

```text
            node._fabric_source = source
```

Set `node._fabric_source` from `source`. Within `python_context`.

### Line 127

```text
    docstrings: dict[int, str] = {}
```

Declare `docstrings` as `dict&#91;int, str&#93;` with `{}`. Within `python_context`.

### Line 128

```text
    for node in nodes:
```

Process each `node` from `nodes`. Within `python_context`.

### Line 129

```text
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
```

Select the branch using `isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))`. Within `python_context`.

### Line 130

```text
            body = node.body
```

Set `body` from `node.body`. Within `python_context`.

### Line 131

```text
            if body and isinstance(body[0], ast.Expr):
```

Select the branch using `body and isinstance(body&#91;0&#93;, ast.Expr)`. Within `python_context`.

### Line 132

```text
                value = body[0].value
```

Set `value` from `body&#91;0&#93;.value`. Within `python_context`.

### Line 133

```text
                if isinstance(value, ast.Constant) and isinstance(value.value, str):
```

Select the branch using `isinstance(value, ast.Constant) and isinstance(value.value, str)`. Within `python_context`.

### Line 134

```text
                    start = getattr(body[0], "lineno", 0)
```

Set `start` from `getattr(body&#91;0&#93;, "lineno", 0)`. Within `python_context`.

### Line 135

```text
                    end = getattr(body[0], "end_lineno", start)
```

Set `end` from `getattr(body&#91;0&#93;, "end_lineno", start)`. Within `python_context`.

### Line 136

```text
                    for line in range(start, (end or start) + 1):
```

Process each `line` from `range(start, (end or start) + 1)`. Within `python_context`.

### Line 137

```text
                        docstrings[line] = getattr(node, "name", "module")
```

Set `docstrings&#91;line&#93;` from `getattr(node, "name", "module")`. Within `python_context`.

### Line 138

```text
    return nodes, docstrings
```

Return `nodes, docstrings` to the caller. Within `python_context`.

### Line 139

```text

```

Separate logical steps without changing execution.

### Line 140

```text

```

Separate logical steps without changing execution.

### Line 141

```text
def explain_python(line: str, number: int, nodes: list[ast.AST], docstrings: dict[int, str]) -> str:
```

Define `explain_python(line: str, number: int, nodes: list&#91;ast.AST&#93;, docstrings: dict&#91;int, str&#93;)` with return type `str`.

### Line 142

```text
    """Explain the narrowest relevant Python statement and its surrounding scope."""
```

Document the purpose and behavior of `explain_python`.

### Line 143

```text
    stripped = line.strip()
```

Set `stripped` from `line.strip()`. Within `explain_python`.

### Line 144

```text
    if not stripped:
```

Select the branch using `not stripped`. Within `explain_python`.

### Line 145

```text
        return "Separate logical steps without changing execution."
```

Return `"Separate logical steps without changing execution."` to the caller. Within `explain_python`.

### Line 146

```text
    if stripped.startswith("#"):
```

Select the branch using `stripped.startswith("#")`. Within `explain_python`.

### Line 147

```text
        return "Record the implementation rationale or boundary: " + stripped.lstrip("# ")
```

Return `"Record the implementation rationale or boundary: " + stripped.lstrip("# ")` to the caller. Within `explain_python`.

### Line 148

```text
    if number in docstrings:
```

Select the branch using `number in docstrings`. Within `explain_python`.

### Line 149

```text
        return f"Document the purpose and behavior of `{docstrings[number]}`."
```

Return `f"Document the purpose and behavior of `{docstrings&#91;number&#93;}`."` to the caller. Within `explain_python`.

### Line 150

```text
    statements = [
```

Set `statements` from `&#91;         node         for node in nodes         if isinstance(node, (ast.stmt, ast.ExceptHandler))         and getattr(node, "lineno", 0) <= number <= (getattr(node, "end_lineno", 0) or 0)     &#93;`. Within `explain_python`.

### Line 151

```text
        node
```

Set `statements` from `&#91;         node         for node in nodes         if isinstance(node, (ast.stmt, ast.ExceptHandler))         and getattr(node, "lineno", 0) <= number <= (getattr(node, "end_lineno", 0) or 0)     &#93;`. Within `explain_python`.

### Line 152

```text
        for node in nodes
```

Set `statements` from `&#91;         node         for node in nodes         if isinstance(node, (ast.stmt, ast.ExceptHandler))         and getattr(node, "lineno", 0) <= number <= (getattr(node, "end_lineno", 0) or 0)     &#93;`. Within `explain_python`.

### Line 153

```text
        if isinstance(node, (ast.stmt, ast.ExceptHandler))
```

Set `statements` from `&#91;         node         for node in nodes         if isinstance(node, (ast.stmt, ast.ExceptHandler))         and getattr(node, "lineno", 0) <= number <= (getattr(node, "end_lineno", 0) or 0)     &#93;`. Within `explain_python`.

### Line 154

```text
        and getattr(node, "lineno", 0) <= number <= (getattr(node, "end_lineno", 0) or 0)
```

Set `statements` from `&#91;         node         for node in nodes         if isinstance(node, (ast.stmt, ast.ExceptHandler))         and getattr(node, "lineno", 0) <= number <= (getattr(node, "end_lineno", 0) or 0)     &#93;`. Within `explain_python`.

### Line 155

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 156

```text
    if not statements:
```

Select the branch using `not statements`. Within `explain_python`.

### Line 157

```text
        return "Complete Python expression syntax used by the surrounding operation."
```

Return `"Complete Python expression syntax used by the surrounding operation."` to the caller. Within `explain_python`.

### Line 158

```text
    node = min(
```

Set `node` from `min(         statements,         key=lambda value: (             (getattr(value, "end_lineno", 0) or 0) - getattr(value, "lineno", 0),             -getattr(value, "col_offset", 0),         ),     )`. Within `explain_python`.

### Line 159

```text
        statements,
```

Set `node` from `min(         statements,         key=lambda value: (             (getattr(value, "end_lineno", 0) or 0) - getattr(value, "lineno", 0),             -getattr(value, "col_offset", 0),         ),     )`. Within `explain_python`.

### Line 160

```text
        key=lambda value: (
```

Set `node` from `min(         statements,         key=lambda value: (             (getattr(value, "end_lineno", 0) or 0) - getattr(value, "lineno", 0),             -getattr(value, "col_offset", 0),         ),     )`. Within `explain_python`.

### Line 161

```text
            (getattr(value, "end_lineno", 0) or 0) - getattr(value, "lineno", 0),
```

Set `node` from `min(         statements,         key=lambda value: (             (getattr(value, "end_lineno", 0) or 0) - getattr(value, "lineno", 0),             -getattr(value, "col_offset", 0),         ),     )`. Within `explain_python`.

### Line 162

```text
            -getattr(value, "col_offset", 0),
```

Set `node` from `min(         statements,         key=lambda value: (             (getattr(value, "end_lineno", 0) or 0) - getattr(value, "lineno", 0),             -getattr(value, "col_offset", 0),         ),     )`. Within `explain_python`.

### Line 163

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 164

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 165

```text
    scope = [
```

Set `scope` from `&#91;         value         for value in nodes         if isinstance(value, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))         and value.lineno <= number <= (value.end_lineno or value.lineno)     &#93;`. Within `explain_python`.

### Line 166

```text
        value
```

Set `scope` from `&#91;         value         for value in nodes         if isinstance(value, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))         and value.lineno <= number <= (value.end_lineno or value.lineno)     &#93;`. Within `explain_python`.

### Line 167

```text
        for value in nodes
```

Set `scope` from `&#91;         value         for value in nodes         if isinstance(value, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))         and value.lineno <= number <= (value.end_lineno or value.lineno)     &#93;`. Within `explain_python`.

### Line 168

```text
        if isinstance(value, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
```

Set `scope` from `&#91;         value         for value in nodes         if isinstance(value, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))         and value.lineno <= number <= (value.end_lineno or value.lineno)     &#93;`. Within `explain_python`.

### Line 169

```text
        and value.lineno <= number <= (value.end_lineno or value.lineno)
```

Set `scope` from `&#91;         value         for value in nodes         if isinstance(value, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))         and value.lineno <= number <= (value.end_lineno or value.lineno)     &#93;`. Within `explain_python`.

### Line 170

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 171

```text
    owner = (
```

Set `owner` from `min(scope, key=lambda value: (value.end_lineno or value.lineno) - value.lineno)         if scope         else None`. Within `explain_python`.

### Line 172

```text
        min(scope, key=lambda value: (value.end_lineno or value.lineno) - value.lineno)
```

Set `owner` from `min(scope, key=lambda value: (value.end_lineno or value.lineno) - value.lineno)         if scope         else None`. Within `explain_python`.

### Line 173

```text
        if scope
```

Set `owner` from `min(scope, key=lambda value: (value.end_lineno or value.lineno) - value.lineno)         if scope         else None`. Within `explain_python`.

### Line 174

```text
        else None
```

Set `owner` from `min(scope, key=lambda value: (value.end_lineno or value.lineno) - value.lineno)         if scope         else None`. Within `explain_python`.

### Line 175

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 176

```text
    context = f" Within `{owner.name}`." if owner else " At module initialization."
```

Set `context` from `f" Within `{owner.name}`." if owner else " At module initialization."`. Within `explain_python`.

### Line 177

```text
    if getattr(node, "lineno", 0) != number and stripped.startswith((")", "]", "}")):
```

Select the branch using `getattr(node, "lineno", 0) != number and stripped.startswith((")", "&#93;", "}"))`. Within `explain_python`.

### Line 178

```text
        return "Close the multi-line expression for the surrounding statement." + context
```

Return `"Close the multi-line expression for the surrounding statement." + context` to the caller. Within `explain_python`.

### Line 179

```text
    if stripped.startswith("@"):
```

Select the branch using `stripped.startswith("@")`. Within `explain_python`.

### Line 180

```text
        return (
```

Return `"Apply a decorator to register or transform the following definition: `"             + stripped&#91;1:&#93;             + "`."` to the caller. Within `explain_python`.

### Line 181

```text
            "Apply a decorator to register or transform the following definition: `"
```

Return `"Apply a decorator to register or transform the following definition: `"             + stripped&#91;1:&#93;             + "`."` to the caller. Within `explain_python`.

### Line 182

```text
            + stripped[1:]
```

Return `"Apply a decorator to register or transform the following definition: `"             + stripped&#91;1:&#93;             + "`."` to the caller. Within `explain_python`.

### Line 183

```text
            + "`."
```

Return `"Apply a decorator to register or transform the following definition: `"             + stripped&#91;1:&#93;             + "`."` to the caller. Within `explain_python`.

### Line 184

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 185

```text
    if isinstance(node, ast.Import):
```

Select the branch using `isinstance(node, ast.Import)`. Within `explain_python`.

### Line 186

```text
        return (
```

Return `"Load dependencies: `" + ", ".join(alias.name for alias in node.names) + "`." + context` to the caller. Within `explain_python`.

### Line 187

```text
            "Load dependencies: `" + ", ".join(alias.name for alias in node.names) + "`." + context
```

Return `"Load dependencies: `" + ", ".join(alias.name for alias in node.names) + "`." + context` to the caller. Within `explain_python`.

### Line 188

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 189

```text
    if isinstance(node, ast.ImportFrom):
```

Select the branch using `isinstance(node, ast.ImportFrom)`. Within `explain_python`.

### Line 190

```text
        names = ", ".join(alias.name for alias in node.names)
```

Set `names` from `", ".join(alias.name for alias in node.names)`. Within `explain_python`.

### Line 191

```text
        return f"Import `{names}` from `{'.' * node.level}{node.module or ''}`." + context
```

Return `f"Import `{names}` from `{'.' * node.level}{node.module or ''}`." + context` to the caller. Within `explain_python`.

### Line 192

```text
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
```

Select the branch using `isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))`. Within `explain_python`.

### Line 193

```text
        mode = "asynchronous " if isinstance(node, ast.AsyncFunctionDef) else ""
```

Set `mode` from `"asynchronous " if isinstance(node, ast.AsyncFunctionDef) else ""`. Within `explain_python`.

### Line 194

```text
        return (
```

Return `f"Define {mode}`{node.name}({expression(node.args)})` "             f"with return type `{expression(node.returns)}`."` to the caller. Within `explain_python`.

### Line 195

```text
            f"Define {mode}`{node.name}({expression(node.args)})` "
```

Return `f"Define {mode}`{node.name}({expression(node.args)})` "             f"with return type `{expression(node.returns)}`."` to the caller. Within `explain_python`.

### Line 196

```text
            f"with return type `{expression(node.returns)}`."
```

Return `f"Define {mode}`{node.name}({expression(node.args)})` "             f"with return type `{expression(node.returns)}`."` to the caller. Within `explain_python`.

### Line 197

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 198

```text
    if isinstance(node, ast.ClassDef):
```

Select the branch using `isinstance(node, ast.ClassDef)`. Within `explain_python`.

### Line 199

```text
        bases = ", ".join(expression(base) for base in node.bases) or "object"
```

Set `bases` from `", ".join(expression(base) for base in node.bases) or "object"`. Within `explain_python`.

### Line 200

```text
        return f"Define `{node.name}` with base contract `{bases}`."
```

Return `f"Define `{node.name}` with base contract `{bases}`."` to the caller. Within `explain_python`.

### Line 201

```text
    if isinstance(node, ast.Assign):
```

Select the branch using `isinstance(node, ast.Assign)`. Within `explain_python`.

### Line 202

```text
        targets = ", ".join(expression(target) for target in node.targets)
```

Set `targets` from `", ".join(expression(target) for target in node.targets)`. Within `explain_python`.

### Line 203

```text
        return f"Set `{targets}` from `{expression(node.value)}`." + context
```

Return `f"Set `{targets}` from `{expression(node.value)}`." + context` to the caller. Within `explain_python`.

### Line 204

```text
    if isinstance(node, ast.AnnAssign):
```

Select the branch using `isinstance(node, ast.AnnAssign)`. Within `explain_python`.

### Line 205

```text
        return (
```

Return `f"Declare `{expression(node.target)}` as `{expression(node.annotation)}` "             f"with `{expression(node.value)}`." + context` to the caller. Within `explain_python`.

### Line 206

```text
            f"Declare `{expression(node.target)}` as `{expression(node.annotation)}` "
```

Return `f"Declare `{expression(node.target)}` as `{expression(node.annotation)}` "             f"with `{expression(node.value)}`." + context` to the caller. Within `explain_python`.

### Line 207

```text
            f"with `{expression(node.value)}`." + context
```

Return `f"Declare `{expression(node.target)}` as `{expression(node.annotation)}` "             f"with `{expression(node.value)}`." + context` to the caller. Within `explain_python`.

### Line 208

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 209

```text
    if isinstance(node, ast.AugAssign):
```

Select the branch using `isinstance(node, ast.AugAssign)`. Within `explain_python`.

### Line 210

```text
        return (
```

Return `f"Update `{expression(node.target)}` using `{type(node.op).__name__}` "             f"and `{expression(node.value)}`." + context` to the caller. Within `explain_python`.

### Line 211

```text
            f"Update `{expression(node.target)}` using `{type(node.op).__name__}` "
```

Return `f"Update `{expression(node.target)}` using `{type(node.op).__name__}` "             f"and `{expression(node.value)}`." + context` to the caller. Within `explain_python`.

### Line 212

```text
            f"and `{expression(node.value)}`." + context
```

Return `f"Update `{expression(node.target)}` using `{type(node.op).__name__}` "             f"and `{expression(node.value)}`." + context` to the caller. Within `explain_python`.

### Line 213

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 214

```text
    if isinstance(node, ast.Return):
```

Select the branch using `isinstance(node, ast.Return)`. Within `explain_python`.

### Line 215

```text
        return f"Return `{expression(node.value)}` to the caller." + context
```

Return `f"Return `{expression(node.value)}` to the caller." + context` to the caller. Within `explain_python`.

### Line 216

```text
    if isinstance(node, ast.Raise):
```

Select the branch using `isinstance(node, ast.Raise)`. Within `explain_python`.

### Line 217

```text
        return (
```

Return `f"Stop this path with `{expression(node.exc)}`; "             "preserve the failure rather than reporting success." + context` to the caller. Within `explain_python`.

### Line 218

```text
            f"Stop this path with `{expression(node.exc)}`; "
```

Return `f"Stop this path with `{expression(node.exc)}`; "             "preserve the failure rather than reporting success." + context` to the caller. Within `explain_python`.

### Line 219

```text
            "preserve the failure rather than reporting success." + context
```

Return `f"Stop this path with `{expression(node.exc)}`; "             "preserve the failure rather than reporting success." + context` to the caller. Within `explain_python`.

### Line 220

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 221

```text
    if isinstance(node, ast.Assert):
```

Select the branch using `isinstance(node, ast.Assert)`. Within `explain_python`.

### Line 222

```text
        return f"Require `{expression(node.test)}`; a false result fails this assertion." + context
```

Return `f"Require `{expression(node.test)}`; a false result fails this assertion." + context` to the caller. Within `explain_python`.

### Line 223

```text
    if isinstance(node, ast.If):
```

Select the branch using `isinstance(node, ast.If)`. Within `explain_python`.

### Line 224

```text
        return f"Select the branch using `{expression(node.test)}`." + context
```

Return `f"Select the branch using `{expression(node.test)}`." + context` to the caller. Within `explain_python`.

### Line 225

```text
    if isinstance(node, (ast.For, ast.AsyncFor)):
```

Select the branch using `isinstance(node, (ast.For, ast.AsyncFor))`. Within `explain_python`.

### Line 226

```text
        return f"Process each `{expression(node.target)}` from `{expression(node.iter)}`." + context
```

Return `f"Process each `{expression(node.target)}` from `{expression(node.iter)}`." + context` to the caller. Within `explain_python`.

### Line 227

```text
    if isinstance(node, ast.While):
```

Select the branch using `isinstance(node, ast.While)`. Within `explain_python`.

### Line 228

```text
        return f"Continue only while `{expression(node.test)}` remains true." + context
```

Return `f"Continue only while `{expression(node.test)}` remains true." + context` to the caller. Within `explain_python`.

### Line 229

```text
    if isinstance(node, (ast.With, ast.AsyncWith)):
```

Select the branch using `isinstance(node, (ast.With, ast.AsyncWith))`. Within `explain_python`.

### Line 230

```text
        managers = ", ".join(expression(item.context_expr) for item in node.items)
```

Set `managers` from `", ".join(expression(item.context_expr) for item in node.items)`. Within `explain_python`.

### Line 231

```text
        return f"Enter resource context `{managers}` and run its cleanup on exit." + context
```

Return `f"Enter resource context `{managers}` and run its cleanup on exit." + context` to the caller. Within `explain_python`.

### Line 232

```text
    if isinstance(node, ast.Try):
```

Select the branch using `isinstance(node, ast.Try)`. Within `explain_python`.

### Line 233

```text
        return "Enter a protected operation with explicit exception or cleanup handling." + context
```

Return `"Enter a protected operation with explicit exception or cleanup handling." + context` to the caller. Within `explain_python`.

### Line 234

```text
    if isinstance(node, ast.ExceptHandler):
```

Select the branch using `isinstance(node, ast.ExceptHandler)`. Within `explain_python`.

### Line 235

```text
        return f"Handle `{expression(node.type)}` failures in the bounded recovery path." + context
```

Return `f"Handle `{expression(node.type)}` failures in the bounded recovery path." + context` to the caller. Within `explain_python`.

### Line 236

```text
    if isinstance(node, ast.Expr):
```

Select the branch using `isinstance(node, ast.Expr)`. Within `explain_python`.

### Line 237

```text
        return (
```

Return `f"Evaluate `{expression(node.value)}` for its documented operation or side effect."             + context` to the caller. Within `explain_python`.

### Line 238

```text
            f"Evaluate `{expression(node.value)}` for its documented operation or side effect."
```

Return `f"Evaluate `{expression(node.value)}` for its documented operation or side effect."             + context` to the caller. Within `explain_python`.

### Line 239

```text
            + context
```

Return `f"Evaluate `{expression(node.value)}` for its documented operation or side effect."             + context` to the caller. Within `explain_python`.

### Line 240

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 241

```text
    if isinstance(node, ast.Delete):
```

Select the branch using `isinstance(node, ast.Delete)`. Within `explain_python`.

### Line 242

```text
        return "Remove the named reference or container member explicitly." + context
```

Return `"Remove the named reference or container member explicitly." + context` to the caller. Within `explain_python`.

### Line 243

```text
    if isinstance(node, ast.Break):
```

Select the branch using `isinstance(node, ast.Break)`. Within `explain_python`.

### Line 244

```text
        return "Stop this loop when its completion or bound has been reached." + context
```

Return `"Stop this loop when its completion or bound has been reached." + context` to the caller. Within `explain_python`.

### Line 245

```text
    if isinstance(node, ast.Continue):
```

Select the branch using `isinstance(node, ast.Continue)`. Within `explain_python`.

### Line 246

```text
        return "Move to the next loop item without running the remaining body." + context
```

Return `"Move to the next loop item without running the remaining body." + context` to the caller. Within `explain_python`.

### Line 247

```text
    if isinstance(node, ast.Pass):
```

Select the branch using `isinstance(node, ast.Pass)`. Within `explain_python`.

### Line 248

```text
        return (
```

Return `"Leave this intentionally empty definition or branch without additional behavior."             + context` to the caller. Within `explain_python`.

### Line 249

```text
            "Leave this intentionally empty definition or branch without additional behavior."
```

Return `"Leave this intentionally empty definition or branch without additional behavior."             + context` to the caller. Within `explain_python`.

### Line 250

```text
            + context
```

Return `"Leave this intentionally empty definition or branch without additional behavior."             + context` to the caller. Within `explain_python`.

### Line 251

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_python`.

### Line 252

```text
    return f"Complete `{type(node).__name__}` syntax in the surrounding operation." + context
```

Return `f"Complete `{type(node).__name__}` syntax in the surrounding operation." + context` to the caller. Within `explain_python`.

### Line 253

```text

```

Separate logical steps without changing execution.

### Line 254

```text

```

Separate logical steps without changing execution.

### Line 255

```text
def explain_config(path: Path, line: str, context: str) -> tuple[str, str]:
```

Define `explain_config(path: Path, line: str, context: str)` with return type `tuple&#91;str, str&#93;`.

### Line 256

```text
    """Explain configuration in terms of the owning file and active section/key."""
```

Document the purpose and behavior of `explain_config`.

### Line 257

```text
    stripped = line.strip()
```

Set `stripped` from `line.strip()`. Within `explain_config`.

### Line 258

```text
    if not stripped:
```

Select the branch using `not stripped`. Within `explain_config`.

### Line 259

```text
        return "Separate configuration groups without changing their values.", context
```

Return `"Separate configuration groups without changing their values.", context` to the caller. Within `explain_config`.

### Line 260

```text
    if stripped.startswith(("#", "--")):
```

Select the branch using `stripped.startswith(("#", "--"))`. Within `explain_config`.

### Line 261

```text
        return "Document configuration intent: " + stripped.lstrip("#- "), context
```

Return `"Document configuration intent: " + stripped.lstrip("#- "), context` to the caller. Within `explain_config`.

### Line 262

```text
    if path.suffix == ".toml":
```

Select the branch using `path.suffix == ".toml"`. Within `explain_config`.

### Line 263

```text
        if stripped.startswith("["):
```

Select the branch using `stripped.startswith("&#91;")`. Within `explain_config`.

### Line 264

```text
            return f"Select the `{stripped.strip('[]')}` configuration table.", stripped.strip("[]")
```

Return `f"Select the `{stripped.strip('&#91;&#93;')}` configuration table.", stripped.strip("&#91;&#93;")` to the caller. Within `explain_config`.

### Line 265

```text
        if "=" in stripped:
```

Select the branch using `"=" in stripped`. Within `explain_config`.

### Line 266

```text
            key, _, value = stripped.partition("=")
```

Set `key, _, value` from `stripped.partition("=")`. Within `explain_config`.

### Line 267

```text
            return f"Set `{key.strip()}` to `{value.strip()}` in `{context or 'root'}`.", context
```

Return `f"Set `{key.strip()}` to `{value.strip()}` in `{context or 'root'}`.", context` to the caller. Within `explain_config`.

### Line 268

```text
    if path.suffix in {".yaml", ".yml"}:
```

Select the branch using `path.suffix in {".yaml", ".yml"}`. Within `explain_config`.

### Line 269

```text
        if ":" in stripped:
```

Select the branch using `":" in stripped`. Within `explain_config`.

### Line 270

```text
            key, _, value = stripped.partition(":")
```

Set `key, _, value` from `stripped.partition(":")`. Within `explain_config`.

### Line 271

```text
            if value.strip():
```

Select the branch using `value.strip()`. Within `explain_config`.

### Line 272

```text
                return (
```

Return `(                     f"Set `{key.strip()}` to `{value.strip()}` in `{context or 'root'}`.",                     context,                 )` to the caller. Within `explain_config`.

### Line 273

```text
                    f"Set `{key.strip()}` to `{value.strip()}` in `{context or 'root'}`.",
```

Return `(                     f"Set `{key.strip()}` to `{value.strip()}` in `{context or 'root'}`.",                     context,                 )` to the caller. Within `explain_config`.

### Line 274

```text
                    context,
```

Return `(                     f"Set `{key.strip()}` to `{value.strip()}` in `{context or 'root'}`.",                     context,                 )` to the caller. Within `explain_config`.

### Line 275

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `explain_config`.

### Line 276

```text
            return f"Begin the `{key.strip()}` configuration group.", key.strip()
```

Return `f"Begin the `{key.strip()}` configuration group.", key.strip()` to the caller. Within `explain_config`.

### Line 277

```text
        if stripped.startswith("-"):
```

Select the branch using `stripped.startswith("-")`. Within `explain_config`.

### Line 278

```text
            return f"Add `{stripped[1:].strip()}` to the active `{context}` sequence.", context
```

Return `f"Add `{stripped&#91;1:&#93;.strip()}` to the active `{context}` sequence.", context` to the caller. Within `explain_config`.

### Line 279

```text
    if path.suffix == ".sql":
```

Select the branch using `path.suffix == ".sql"`. Within `explain_config`.

### Line 280

```text
        return (
```

Return `(             f"Execute database syntax `{stripped}`; "             "surrounding statements identify the affected resource.",             context,         )` to the caller. Within `explain_config`.

### Line 281

```text
            f"Execute database syntax `{stripped}`; "
```

Return `(             f"Execute database syntax `{stripped}`; "             "surrounding statements identify the affected resource.",             context,         )` to the caller. Within `explain_config`.

### Line 282

```text
            "surrounding statements identify the affected resource.",
```

Return `(             f"Execute database syntax `{stripped}`; "             "surrounding statements identify the affected resource.",             context,         )` to the caller. Within `explain_config`.

### Line 283

```text
            context,
```

Return `(             f"Execute database syntax `{stripped}`; "             "surrounding statements identify the affected resource.",             context,         )` to the caller. Within `explain_config`.

### Line 284

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_config`.

### Line 285

```text
    if path.suffix == ".xml":
```

Select the branch using `path.suffix == ".xml"`. Within `explain_config`.

### Line 286

```text
        match = re.fullmatch(r"<([\w.-]+)>(.*?)</\1>", stripped)
```

Set `match` from `re.fullmatch(r"<(&#91;\w.-&#93;+)>(.*?)</\1>", stripped)`. Within `explain_config`.

### Line 287

```text
        if match:
```

Select the branch using `match`. Within `explain_config`.

### Line 288

```text
            return f"Set XML option `{match[1]}` to `{match[2]}`.", context
```

Return `f"Set XML option `{match&#91;1&#93;}` to `{match&#91;2&#93;}`.", context` to the caller. Within `explain_config`.

### Line 289

```text
        return f"Define XML configuration structure `{stripped}` for this service.", context
```

Return `f"Define XML configuration structure `{stripped}` for this service.", context` to the caller. Within `explain_config`.

### Line 290

```text
    if path.suffix == ".json":
```

Select the branch using `path.suffix == ".json"`. Within `explain_config`.

### Line 291

```text
        if ":" in stripped:
```

Select the branch using `":" in stripped`. Within `explain_config`.

### Line 292

```text
            key, _, value = stripped.partition(":")
```

Set `key, _, value` from `stripped.partition(":")`. Within `explain_config`.

### Line 293

```text
            return (
```

Return `(                 f"Encode field `{key.strip().strip(chr(34))}` as "                 f"`{value.strip().rstrip(',')}` in the integration payload.",                 context,             )` to the caller. Within `explain_config`.

### Line 294

```text
                f"Encode field `{key.strip().strip(chr(34))}` as "
```

Return `(                 f"Encode field `{key.strip().strip(chr(34))}` as "                 f"`{value.strip().rstrip(',')}` in the integration payload.",                 context,             )` to the caller. Within `explain_config`.

### Line 295

```text
                f"`{value.strip().rstrip(',')}` in the integration payload.",
```

Return `(                 f"Encode field `{key.strip().strip(chr(34))}` as "                 f"`{value.strip().rstrip(',')}` in the integration payload.",                 context,             )` to the caller. Within `explain_config`.

### Line 296

```text
                context,
```

Return `(                 f"Encode field `{key.strip().strip(chr(34))}` as "                 f"`{value.strip().rstrip(',')}` in the integration payload.",                 context,             )` to the caller. Within `explain_config`.

### Line 297

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `explain_config`.

### Line 298

```text
        return "Complete the JSON array/object structure consumed by the integration.", context
```

Return `"Complete the JSON array/object structure consumed by the integration.", context` to the caller. Within `explain_config`.

### Line 299

```text
    if path.name in {".gitignore", ".dockerignore", ".graphifyignore"}:
```

Select the branch using `path.name in {".gitignore", ".dockerignore", ".graphifyignore"}`. Within `explain_config`.

### Line 300

```text
        owner = {
```

Set `owner` from `{             ".gitignore": "version control",             ".dockerignore": "the container build context",             ".graphifyignore": "the Graphify corpus",         }&#91;path.name&#93;`. Within `explain_config`.

### Line 301

```text
            ".gitignore": "version control",
```

Set `owner` from `{             ".gitignore": "version control",             ".dockerignore": "the container build context",             ".graphifyignore": "the Graphify corpus",         }&#91;path.name&#93;`. Within `explain_config`.

### Line 302

```text
            ".dockerignore": "the container build context",
```

Set `owner` from `{             ".gitignore": "version control",             ".dockerignore": "the container build context",             ".graphifyignore": "the Graphify corpus",         }&#91;path.name&#93;`. Within `explain_config`.

### Line 303

```text
            ".graphifyignore": "the Graphify corpus",
```

Set `owner` from `{             ".gitignore": "version control",             ".dockerignore": "the container build context",             ".graphifyignore": "the Graphify corpus",         }&#91;path.name&#93;`. Within `explain_config`.

### Line 304

```text
        }[path.name]
```

Close the multi-line expression for the surrounding statement. Within `explain_config`.

### Line 305

```text
        return f"Exclude paths matching `{stripped}` from {owner}.", context
```

Return `f"Exclude paths matching `{stripped}` from {owner}.", context` to the caller. Within `explain_config`.

### Line 306

```text
    if path.name == ".python-version":
```

Select the branch using `path.name == ".python-version"`. Within `explain_config`.

### Line 307

```text
        return f"Select Python `{stripped}` for the project environment.", context
```

Return `f"Select Python `{stripped}` for the project environment.", context` to the caller. Within `explain_config`.

### Line 308

```text
    if path.name == "CODEOWNERS":
```

Select the branch using `path.name == "CODEOWNERS"`. Within `explain_config`.

### Line 309

```text
        return f"Assign review ownership using the GitHub rule `{stripped}`.", context
```

Return `f"Assign review ownership using the GitHub rule `{stripped}`.", context` to the caller. Within `explain_config`.

### Line 310

```text
    if path.name == "Dockerfile":
```

Select the branch using `path.name == "Dockerfile"`. Within `explain_config`.

### Line 311

```text
        instruction, _, arguments = stripped.partition(" ")
```

Set `instruction, _, arguments` from `stripped.partition(" ")`. Within `explain_config`.

### Line 312

```text
        return f"Apply container build instruction `{instruction}` with `{arguments}`.", context
```

Return `f"Apply container build instruction `{instruction}` with `{arguments}`.", context` to the caller. Within `explain_config`.

### Line 313

```text
    if path.suffix == ".sh" or path.name == "Makefile":
```

Select the branch using `path.suffix == ".sh" or path.name == "Makefile"`. Within `explain_config`.

### Line 314

```text
        return (
```

Return `(             f"Run workflow step `{stripped}`; failures remain visible to the caller.",             context,         )` to the caller. Within `explain_config`.

### Line 315

```text
            f"Run workflow step `{stripped}`; failures remain visible to the caller.",
```

Return `(             f"Run workflow step `{stripped}`; failures remain visible to the caller.",             context,         )` to the caller. Within `explain_config`.

### Line 316

```text
            context,
```

Return `(             f"Run workflow step `{stripped}`; failures remain visible to the caller.",             context,         )` to the caller. Within `explain_config`.

### Line 317

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `explain_config`.

### Line 318

```text
    return f"Continue the `{context or path.name}` configuration expression `{stripped}`.", context
```

Return `f"Continue the `{context or path.name}` configuration expression `{stripped}`.", context` to the caller. Within `explain_config`.

### Line 319

```text

```

Separate logical steps without changing execution.

### Line 320

```text

```

Separate logical steps without changing execution.

### Line 321

```text
def render(path: Path) -> tuple[str, dict[str, object]]:
```

Define `render(path: Path)` with return type `tuple&#91;str, dict&#91;str, object&#93;&#93;`.

### Line 322

```text
    """Render source and explanations without altering the source itself."""
```

Document the purpose and behavior of `render`.

### Line 323

```text
    data = path.read_bytes()
```

Set `data` from `path.read_bytes()`. Within `render`.

### Line 324

```text
    text = data.decode("utf-8")
```

Set `text` from `data.decode("utf-8")`. Within `render`.

### Line 325

```text
    relative = path.relative_to(ROOT).as_posix()
```

Set `relative` from `path.relative_to(ROOT).as_posix()`. Within `render`.

### Line 326

```text
    sha = digest(data)
```

Set `sha` from `digest(data)`. Within `render`.

### Line 327

```text
    intent = MODULE_INTENT.get(path.stem, "the behavior defined by this source file")
```

Set `intent` from `MODULE_INTENT.get(path.stem, "the behavior defined by this source file")`. Within `render`.

### Line 328

```text
    lines = text.splitlines()
```

Set `lines` from `text.splitlines()`. Within `render`.

### Line 329

```text
    title = f"# `{relative}`\n\nGenerated; edit the source or generator, then regenerate.\n\n"
```

Set `title` from `f"# `{relative}`\n\nGenerated; edit the source or generator, then regenerate.\n\n"`. Within `render`.

### Line 330

```text
    title += f"Purpose: {intent}.\n\nSHA-256: `{sha}` · {len(lines)} source lines.\n\n"
```

Update `title` using `Add` and `f"Purpose: {intent}.\n\nSHA-256: `{sha}` · {len(lines)} source lines.\n\n"`. Within `render`.

### Line 331

```text
    depth = len(Path(relative).parts)
```

Set `depth` from `len(Path(relative).parts)`. Within `render`.

### Line 332

```text
    title += (
```

Update `title` using `Add` and `f"&#91;Source&#93;({'../' * (depth + 1)}{relative}) · "         f"&#91;Walkthrough index&#93;({'../' * (depth - 1)}index.md)\n\n"`. Within `render`.

### Line 333

```text
        f"[Source]({'../' * (depth + 1)}{relative}) · "
```

Update `title` using `Add` and `f"&#91;Source&#93;({'../' * (depth + 1)}{relative}) · "         f"&#91;Walkthrough index&#93;({'../' * (depth - 1)}index.md)\n\n"`. Within `render`.

### Line 334

```text
        f"[Walkthrough index]({'../' * (depth - 1)}index.md)\n\n"
```

Update `title` using `Add` and `f"&#91;Source&#93;({'../' * (depth + 1)}{relative}) · "         f"&#91;Walkthrough index&#93;({'../' * (depth - 1)}index.md)\n\n"`. Within `render`.

### Line 335

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `render`.

### Line 336

```text
    rendered = [title]
```

Set `rendered` from `&#91;title&#93;`. Within `render`.

### Line 337

```text
    nodes, docstrings = python_context(text) if path.suffix == ".py" else ([], {})
```

Set `nodes, docstrings` from `python_context(text) if path.suffix == ".py" else (&#91;&#93;, {})`. Within `render`.

### Line 338

```text
    context = ""
```

Set `context` from `""`. Within `render`.

### Line 339

```text
    for number, line in enumerate(lines, 1):
```

Process each `number, line` from `enumerate(lines, 1)`. Within `render`.

### Line 340

```text
        if path.suffix == ".py":
```

Select the branch using `path.suffix == ".py"`. Within `render`.

### Line 341

```text
            explanation = explain_python(line, number, nodes, docstrings)
```

Set `explanation` from `explain_python(line, number, nodes, docstrings)`. Within `render`.

### Line 342

```text
        else:
```

Select the branch using `path.suffix == ".py"`. Within `render`.

### Line 343

```text
            explanation, context = explain_config(path, line, context)
```

Set `explanation, context` from `explain_config(path, line, context)`. Within `render`.

### Line 344

```text
        explanation = explanation.replace("[", "&#91;").replace("]", "&#93;")
```

Set `explanation` from `explanation.replace("&#91;", "&#91;").replace("&#93;", "&#93;")`. Within `render`.

### Line 345

```text
        rendered.append(f"### Line {number}\n\n")
```

Evaluate `rendered.append(f"### Line {number}\n\n")` for its documented operation or side effect. Within `render`.

### Line 346

```text
        fence = "`" * max(3, max((len(value) for value in re.findall(r"`+", line)), default=0) + 1)
```

Set `fence` from `"`" * max(3, max((len(value) for value in re.findall(r"`+", line)), default=0) + 1)`. Within `render`.

### Line 347

```text
        rendered.append(f"{fence}text\n{line}\n{fence}\n\n{explanation}\n\n")
```

Evaluate `rendered.append(f"{fence}text\n{line}\n{fence}\n\n{explanation}\n\n")` for its documented operation or side effect. Within `render`.

### Line 348

```text
    return "".join(rendered).rstrip() + "\n", {
```

Return `"".join(rendered).rstrip() + "\n", {         "source": relative,         "sha256": sha,         "lines": len(lines),     }` to the caller. Within `render`.

### Line 349

```text
        "source": relative,
```

Return `"".join(rendered).rstrip() + "\n", {         "source": relative,         "sha256": sha,         "lines": len(lines),     }` to the caller. Within `render`.

### Line 350

```text
        "sha256": sha,
```

Return `"".join(rendered).rstrip() + "\n", {         "source": relative,         "sha256": sha,         "lines": len(lines),     }` to the caller. Within `render`.

### Line 351

```text
        "lines": len(lines),
```

Return `"".join(rendered).rstrip() + "\n", {         "source": relative,         "sha256": sha,         "lines": len(lines),     }` to the caller. Within `render`.

### Line 352

```text
    }
```

Close the multi-line expression for the surrounding statement. Within `render`.

### Line 353

```text

```

Separate logical steps without changing execution.

### Line 354

```text

```

Separate logical steps without changing execution.

### Line 355

```text
def expected() -> dict[Path, str]:
```

Define `expected()` with return type `dict&#91;Path, str&#93;`.

### Line 356

```text
    """Build the complete deterministic generated artifact set in memory."""
```

Document the purpose and behavior of `expected`.

### Line 357

```text
    artifacts: dict[Path, str] = {}
```

Declare `artifacts` as `dict&#91;Path, str&#93;` with `{}`. Within `expected`.

### Line 358

```text
    manifest: list[dict[str, object]] = []
```

Declare `manifest` as `list&#91;dict&#91;str, object&#93;&#93;` with `&#91;&#93;`. Within `expected`.

### Line 359

```text
    index = [
```

Set `index` from `&#91;         "# Source walkthrough\n\n"         "Generated explanations of every authored executable/configuration line.\n\n"     &#93;`. Within `expected`.

### Line 360

```text
        "# Source walkthrough\n\n"
```

Set `index` from `&#91;         "# Source walkthrough\n\n"         "Generated explanations of every authored executable/configuration line.\n\n"     &#93;`. Within `expected`.

### Line 361

```text
        "Generated explanations of every authored executable/configuration line.\n\n"
```

Set `index` from `&#91;         "# Source walkthrough\n\n"         "Generated explanations of every authored executable/configuration line.\n\n"     &#93;`. Within `expected`.

### Line 362

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `expected`.

### Line 363

```text
    index.append(
```

Evaluate `index.append(         "Source hashes and exact line counts bind these pages to the implementation. "         "Blank lines and delimiters are included. Dependencies, model weights, lockfiles, "         "runtime evidence, and Markdown prose are excluded.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 364

```text
        "Source hashes and exact line counts bind these pages to the implementation. "
```

Evaluate `index.append(         "Source hashes and exact line counts bind these pages to the implementation. "         "Blank lines and delimiters are included. Dependencies, model weights, lockfiles, "         "runtime evidence, and Markdown prose are excluded.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 365

```text
        "Blank lines and delimiters are included. Dependencies, model weights, lockfiles, "
```

Evaluate `index.append(         "Source hashes and exact line counts bind these pages to the implementation. "         "Blank lines and delimiters are included. Dependencies, model weights, lockfiles, "         "runtime evidence, and Markdown prose are excluded.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 366

```text
        "runtime evidence, and Markdown prose are excluded.\n\n"
```

Evaluate `index.append(         "Source hashes and exact line counts bind these pages to the implementation. "         "Blank lines and delimiters are included. Dependencies, model weights, lockfiles, "         "runtime evidence, and Markdown prose are excluded.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 367

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `expected`.

### Line 368

```text
    index.append(
```

Evaluate `index.append(         "The automated explanation names syntax, scope, and values. Read it alongside "         "the architecture and API guides for design rationale; it does not replace "         "review or prove correctness.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 369

```text
        "The automated explanation names syntax, scope, and values. Read it alongside "
```

Evaluate `index.append(         "The automated explanation names syntax, scope, and values. Read it alongside "         "the architecture and API guides for design rationale; it does not replace "         "review or prove correctness.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 370

```text
        "the architecture and API guides for design rationale; it does not replace "
```

Evaluate `index.append(         "The automated explanation names syntax, scope, and values. Read it alongside "         "the architecture and API guides for design rationale; it does not replace "         "review or prove correctness.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 371

```text
        "review or prove correctness.\n\n"
```

Evaluate `index.append(         "The automated explanation names syntax, scope, and values. Read it alongside "         "the architecture and API guides for design rationale; it does not replace "         "review or prove correctness.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 372

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `expected`.

### Line 373

```text
    index.append(
```

Evaluate `index.append(         "Regenerate with `python tools/documentation.py generate`; "         "verify with `python tools/documentation.py check`.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 374

```text
        "Regenerate with `python tools/documentation.py generate`; "
```

Evaluate `index.append(         "Regenerate with `python tools/documentation.py generate`; "         "verify with `python tools/documentation.py check`.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 375

```text
        "verify with `python tools/documentation.py check`.\n\n"
```

Evaluate `index.append(         "Regenerate with `python tools/documentation.py generate`; "         "verify with `python tools/documentation.py check`.\n\n"     )` for its documented operation or side effect. Within `expected`.

### Line 376

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `expected`.

### Line 377

```text
    for path in sources():
```

Process each `path` from `sources()`. Within `expected`.

### Line 378

```text
        content, record = render(path)
```

Set `content, record` from `render(path)`. Within `expected`.

### Line 379

```text
        target = OUTPUT / (str(record["source"]) + ".md")
```

Set `target` from `OUTPUT / (str(record&#91;"source"&#93;) + ".md")`. Within `expected`.

### Line 380

```text
        artifacts[target] = content
```

Set `artifacts&#91;target&#93;` from `content`. Within `expected`.

### Line 381

```text
        manifest.append(record)
```

Evaluate `manifest.append(record)` for its documented operation or side effect. Within `expected`.

### Line 382

```text
        index.append(
```

Evaluate `index.append(             f"- &#91;`{record&#91;'source'&#93;}`&#93;({record&#91;'source'&#93;}.md) — {record&#91;'lines'&#93;} lines.\n"         )` for its documented operation or side effect. Within `expected`.

### Line 383

```text
            f"- [`{record['source']}`]({record['source']}.md) — {record['lines']} lines.\n"
```

Evaluate `index.append(             f"- &#91;`{record&#91;'source'&#93;}`&#93;({record&#91;'source'&#93;}.md) — {record&#91;'lines'&#93;} lines.\n"         )` for its documented operation or side effect. Within `expected`.

### Line 384

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `expected`.

### Line 385

```text
    artifacts[OUTPUT / "index.md"] = "".join(index).rstrip() + "\n"
```

Set `artifacts&#91;OUTPUT / "index.md"&#93;` from `"".join(index).rstrip() + "\n"`. Within `expected`.

### Line 386

```text
    artifacts[OUTPUT / "manifest.json"] = (
```

Set `artifacts&#91;OUTPUT / "manifest.json"&#93;` from `json.dumps({"format": 1, "files": manifest}, indent=2) + "\n"`. Within `expected`.

### Line 387

```text
        json.dumps({"format": 1, "files": manifest}, indent=2) + "\n"
```

Set `artifacts&#91;OUTPUT / "manifest.json"&#93;` from `json.dumps({"format": 1, "files": manifest}, indent=2) + "\n"`. Within `expected`.

### Line 388

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `expected`.

### Line 389

```text
    return artifacts
```

Return `artifacts` to the caller. Within `expected`.

### Line 390

```text

```

Separate logical steps without changing execution.

### Line 391

```text

```

Separate logical steps without changing execution.

### Line 392

```text
def check_links() -> list[str]:
```

Define `check_links()` with return type `list&#91;str&#93;`.

### Line 393

```text
    """Check repository-local Markdown destinations, excluding fenced examples."""
```

Document the purpose and behavior of `check_links`.

### Line 394

```text
    failures: list[str] = []
```

Declare `failures` as `list&#91;str&#93;` with `&#91;&#93;`. Within `check_links`.

### Line 395

```text
    for path in ROOT.rglob("*.md"):
```

Process each `path` from `ROOT.rglob("*.md")`. Within `check_links`.

### Line 396

```text
        if set(path.relative_to(ROOT).parts) & (EXCLUDED_PARTS - {"source-walkthrough"}):
```

Select the branch using `set(path.relative_to(ROOT).parts) & (EXCLUDED_PARTS - {"source-walkthrough"})`. Within `check_links`.

### Line 397

```text
            continue
```

Move to the next loop item without running the remaining body. Within `check_links`.

### Line 398

```text
        text = re.sub(r"(?ms)^(`{3,}|~{3,}).*?^\1\s*$", "", path.read_text())
```

Set `text` from `re.sub(r"(?ms)^(`{3,}|~{3,}).*?^\1\s*$", "", path.read_text())`. Within `check_links`.

### Line 399

```text
        for raw in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", text):
```

Process each `raw` from `re.findall(r"(?<!!)\&#91;&#91;^\&#93;&#93;*\&#93;\((&#91;^)&#93;+)\)", text)`. Within `check_links`.

### Line 400

```text
            target = raw.split(' "', 1)[0].strip("<>")
```

Set `target` from `raw.split(' "', 1)&#91;0&#93;.strip("<>")`. Within `check_links`.

### Line 401

```text
            if not target or target.startswith(("http:", "https:", "mailto:", "#")):
```

Select the branch using `not target or target.startswith(("http:", "https:", "mailto:", "#"))`. Within `check_links`.

### Line 402

```text
                continue
```

Move to the next loop item without running the remaining body. Within `check_links`.

### Line 403

```text
            destination = unquote(target.split("#", 1)[0])
```

Set `destination` from `unquote(target.split("#", 1)&#91;0&#93;)`. Within `check_links`.

### Line 404

```text
            if destination and not (path.parent / destination).exists():
```

Select the branch using `destination and not (path.parent / destination).exists()`. Within `check_links`.

### Line 405

```text
                failures.append(f"{path.relative_to(ROOT)}: missing link {destination}")
```

Evaluate `failures.append(f"{path.relative_to(ROOT)}: missing link {destination}")` for its documented operation or side effect. Within `check_links`.

### Line 406

```text
    return failures
```

Return `failures` to the caller. Within `check_links`.

### Line 407

```text

```

Separate logical steps without changing execution.

### Line 408

```text

```

Separate logical steps without changing execution.

### Line 409

```text
def main() -> int:
```

Define `main()` with return type `int`.

### Line 410

```text
    """Generate owned outputs, or fail when source coverage/docs links drift."""
```

Document the purpose and behavior of `main`.

### Line 411

```text
    parser = argparse.ArgumentParser(description=__doc__)
```

Set `parser` from `argparse.ArgumentParser(description=__doc__)`. Within `main`.

### Line 412

```text
    parser.add_argument("action", choices=("generate", "check"))
```

Evaluate `parser.add_argument("action", choices=("generate", "check"))` for its documented operation or side effect. Within `main`.

### Line 413

```text
    args = parser.parse_args()
```

Set `args` from `parser.parse_args()`. Within `main`.

### Line 414

```text
    artifacts = expected()
```

Set `artifacts` from `expected()`. Within `main`.

### Line 415

```text
    if args.action == "generate":
```

Select the branch using `args.action == "generate"`. Within `main`.

### Line 416

```text
        # Remove only pages previously owned by this generator, never unknown files.
```

Record the implementation rationale or boundary: Remove only pages previously owned by this generator, never unknown files.

### Line 417

```text
        for path in OUTPUT.rglob("*.md"):
```

Process each `path` from `OUTPUT.rglob("*.md")`. Within `main`.

### Line 418

```text
            if path not in artifacts:
```

Select the branch using `path not in artifacts`. Within `main`.

### Line 419

```text
                with path.open(encoding="utf-8") as stream:
```

Enter resource context `path.open(encoding="utf-8")` and run its cleanup on exit. Within `main`.

### Line 420

```text
                    header = stream.read(300)
```

Set `header` from `stream.read(300)`. Within `main`.

### Line 421

```text
                if "\n\nGenerated; edit the source or generator, then regenerate.\n" in header:
```

Select the branch using `"\n\nGenerated; edit the source or generator, then regenerate.\n" in header`. Within `main`.

### Line 422

```text
                    path.unlink()
```

Evaluate `path.unlink()` for its documented operation or side effect. Within `main`.

### Line 423

```text
        for path, content in artifacts.items():
```

Process each `path, content` from `artifacts.items()`. Within `main`.

### Line 424

```text
            path.parent.mkdir(parents=True, exist_ok=True)
```

Evaluate `path.parent.mkdir(parents=True, exist_ok=True)` for its documented operation or side effect. Within `main`.

### Line 425

```text
            path.write_text(content, encoding="utf-8")
```

Evaluate `path.write_text(content, encoding="utf-8")` for its documented operation or side effect. Within `main`.

### Line 426

```text
        print(f"Generated {len(artifacts) - 2} source walkthroughs.")
```

Evaluate `print(f"Generated {len(artifacts) - 2} source walkthroughs.")` for its documented operation or side effect. Within `main`.

### Line 427

```text
        return 0
```

Return `0` to the caller. Within `main`.

### Line 428

```text
    failures = [
```

Set `failures` from `&#91;         f"stale or missing: {path.relative_to(ROOT)}"         for path, content in artifacts.items()         if not path.exists() or path.read_text(encoding="utf-8") != content     &#93;`. Within `main`.

### Line 429

```text
        f"stale or missing: {path.relative_to(ROOT)}"
```

Set `failures` from `&#91;         f"stale or missing: {path.relative_to(ROOT)}"         for path, content in artifacts.items()         if not path.exists() or path.read_text(encoding="utf-8") != content     &#93;`. Within `main`.

### Line 430

```text
        for path, content in artifacts.items()
```

Set `failures` from `&#91;         f"stale or missing: {path.relative_to(ROOT)}"         for path, content in artifacts.items()         if not path.exists() or path.read_text(encoding="utf-8") != content     &#93;`. Within `main`.

### Line 431

```text
        if not path.exists() or path.read_text(encoding="utf-8") != content
```

Set `failures` from `&#91;         f"stale or missing: {path.relative_to(ROOT)}"         for path, content in artifacts.items()         if not path.exists() or path.read_text(encoding="utf-8") != content     &#93;`. Within `main`.

### Line 432

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 433

```text
    actual = {path for path in OUTPUT.rglob("*") if path.is_file()} if OUTPUT.exists() else set()
```

Set `actual` from `{path for path in OUTPUT.rglob("*") if path.is_file()} if OUTPUT.exists() else set()`. Within `main`.

### Line 434

```text
    failures.extend(
```

Evaluate `failures.extend(         f"orphaned walkthrough: {path.relative_to(ROOT)}"         for path in sorted(actual - artifacts.keys())     )` for its documented operation or side effect. Within `main`.

### Line 435

```text
        f"orphaned walkthrough: {path.relative_to(ROOT)}"
```

Evaluate `failures.extend(         f"orphaned walkthrough: {path.relative_to(ROOT)}"         for path in sorted(actual - artifacts.keys())     )` for its documented operation or side effect. Within `main`.

### Line 436

```text
        for path in sorted(actual - artifacts.keys())
```

Evaluate `failures.extend(         f"orphaned walkthrough: {path.relative_to(ROOT)}"         for path in sorted(actual - artifacts.keys())     )` for its documented operation or side effect. Within `main`.

### Line 437

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 438

```text
    failures.extend(check_links())
```

Evaluate `failures.extend(check_links())` for its documented operation or side effect. Within `main`.

### Line 439

```text
    if failures:
```

Select the branch using `failures`. Within `main`.

### Line 440

```text
        print("\n".join(failures), file=sys.stderr)
```

Evaluate `print("\n".join(failures), file=sys.stderr)` for its documented operation or side effect. Within `main`.

### Line 441

```text
        return 1
```

Return `1` to the caller. Within `main`.

### Line 442

```text
    print(f"Documentation verified: {len(artifacts) - 2} source files and local Markdown links.")
```

Evaluate `print(f"Documentation verified: {len(artifacts) - 2} source files and local Markdown links.")` for its documented operation or side effect. Within `main`.

### Line 443

```text
    return 0
```

Return `0` to the caller. Within `main`.

### Line 444

```text

```

Separate logical steps without changing execution.

### Line 445

```text

```

Separate logical steps without changing execution.

### Line 446

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 447

```text
    raise SystemExit(main())
```

Stop this path with `SystemExit(main())`; preserve the failure rather than reporting success. At module initialization.
