FROM ghcr.io/astral-sh/uv@sha256:e5b65587bce7de595f299855d7385fe7fca39b8a74baa261ba1b7147afa78e58
WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy
COPY pyproject.toml uv.lock README.md LICENSE ./
COPY src ./src
RUN uv sync --locked --no-dev --extra api --extra telemetry
USER 65532:65532
EXPOSE 18080
CMD ["/app/.venv/bin/fabric", "serve", "--host", "0.0.0.0", "--port", "18080"]
