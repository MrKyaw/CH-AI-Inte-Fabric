# `Dockerfile`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `27b78ac326fbdeb345ea5c9564a6721ba5bdff1b50312be5d5a1d4c890d7d19a` · 9 source lines.

[Source](../../Dockerfile) · [Walkthrough index](index.md)

### Line 1

```text
FROM ghcr.io/astral-sh/uv@sha256:e5b65587bce7de595f299855d7385fe7fca39b8a74baa261ba1b7147afa78e58
```

Apply container build instruction `FROM` with `ghcr.io/astral-sh/uv@sha256:e5b65587bce7de595f299855d7385fe7fca39b8a74baa261ba1b7147afa78e58`.

### Line 2

```text
WORKDIR /app
```

Apply container build instruction `WORKDIR` with `/app`.

### Line 3

```text
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy
```

Apply container build instruction `ENV` with `UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy`.

### Line 4

```text
COPY pyproject.toml uv.lock README.md LICENSE ./
```

Apply container build instruction `COPY` with `pyproject.toml uv.lock README.md LICENSE ./`.

### Line 5

```text
COPY src ./src
```

Apply container build instruction `COPY` with `src ./src`.

### Line 6

```text
RUN uv sync --locked --no-dev --extra api --extra telemetry
```

Apply container build instruction `RUN` with `uv sync --locked --no-dev --extra api --extra telemetry`.

### Line 7

```text
USER 65532:65532
```

Apply container build instruction `USER` with `65532:65532`.

### Line 8

```text
EXPOSE 18080
```

Apply container build instruction `EXPOSE` with `18080`.

### Line 9

```text
CMD ["/app/.venv/bin/fabric", "serve", "--host", "0.0.0.0", "--port", "18080"]
```

Apply container build instruction `CMD` with `&#91;"/app/.venv/bin/fabric", "serve", "--host", "0.0.0.0", "--port", "18080"&#93;`.
