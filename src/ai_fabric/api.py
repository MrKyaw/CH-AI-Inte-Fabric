"""Constrained HTTP API; bearer credentials bind tenant scope on the server."""

import hmac
import json
import os
from collections.abc import Iterator
from datetime import datetime
from threading import BoundedSemaphore
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import Field, ValidationError

from ai_fabric import FabricClient, FabricConfig, FabricError
from ai_fabric.errors import TenantError
from ai_fabric.http_limits import RequestSizeLimit
from ai_fabric.types import (
    Document,
    FeatureEvent,
    FeatureValue,
    InsertReceipt,
    RagAnswer,
    Record,
    SearchHit,
)


class SearchRequest(Record):
    embedding: list[float] = Field(min_length=1, max_length=4096)
    k: int = Field(default=5, ge=1, le=100)
    metadata: dict[str, str] = Field(default_factory=dict)


class DocumentBatch(Record):
    documents: list[Document] = Field(min_length=1, max_length=1000)


class FeatureBatch(Record):
    events: list[FeatureEvent] = Field(min_length=1, max_length=1000)


class FeatureRequest(Record):
    entity_id: str = Field(min_length=1)
    names: list[str] = Field(min_length=1, max_length=100)
    at: datetime
    available_at: datetime | None = None
    max_age_seconds: float | None = Field(default=None, ge=0)


def create_app(
    config: FabricConfig | None = None, *, tokens: dict[str, str] | None = None
) -> FastAPI:
    settings = config or FabricConfig.from_env()
    credentials = (
        tokens if tokens is not None else json.loads(os.environ.get("FABRIC_API_TOKENS", "{}"))
    )
    if not isinstance(credentials, dict) or not all(
        isinstance(key, str) and len(key) >= 16 and isinstance(value, str) and value
        for key, value in credentials.items()
    ):
        raise ValueError("API credentials must map tokens of at least 16 characters to tenants")
    app = FastAPI(title="AI Integration Fabric", version="0.1.0")

    app.add_middleware(RequestSizeLimit)
    admission = BoundedSemaphore(settings.max_concurrency)

    @app.exception_handler(FabricError)
    async def fabric_error(_: Request, exc: FabricError) -> JSONResponse:
        return JSONResponse(
            status_code=403 if isinstance(exc, TenantError) else 503,
            content={"detail": str(exc), "query_id": exc.query_id},
        )

    @app.exception_handler(RequestValidationError)
    async def invalid_body(_: Request, exc: RequestValidationError) -> JSONResponse:
        return JSONResponse(status_code=422, content={"detail": "invalid request body"})

    @app.exception_handler(ValueError)
    async def bad_value(_: Request, exc: ValueError) -> JSONResponse:
        # Validation details may contain user text, so return a fixed boundary message.
        return JSONResponse(status_code=422, content={"detail": "invalid scoped operation"})

    def scoped_client(
        authorization: Annotated[str | None, Header()] = None,
    ) -> Iterator[FabricClient]:
        token = (authorization or "").removeprefix("Bearer ")
        tenant = next(
            (
                value
                for key, value in credentials.items()
                if hmac.compare_digest(key.encode(), token.encode())
            ),
            None,
        )
        if not tenant or not (authorization or "").startswith("Bearer "):
            raise HTTPException(status_code=401, detail="valid bearer credential required")
        if not admission.acquire(blocking=False):
            raise HTTPException(status_code=503, detail="request capacity exhausted")
        try:
            scoped = settings.model_copy(update={"tenant_id": tenant})
            with FabricClient(scoped) as client:
                yield client
        finally:
            admission.release()

    Client = Annotated[FabricClient, Depends(scoped_client)]

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/ready")
    def ready(client: Client) -> dict[str, str]:
        client.query("SELECT 1")
        return {"status": "ready"}

    @app.post("/documents", response_model=InsertReceipt)
    def documents(body: DocumentBatch, client: Client) -> InsertReceipt:
        return client.insert_documents(body.documents)

    @app.post("/search", response_model=list[SearchHit])
    def search(body: SearchRequest, client: Client) -> list[SearchHit]:
        return client.search_vectors(body.embedding, k=body.k, metadata=body.metadata)

    @app.post("/rag", response_model=RagAnswer)
    def rag(body: SearchRequest, client: Client) -> RagAnswer:
        from ai_fabric.rag import ExtractiveRag

        return ExtractiveRag(client).answer(body.embedding, k=body.k, metadata=body.metadata)

    @app.post("/features", response_model=InsertReceipt)
    def features(body: FeatureBatch, client: Client) -> InsertReceipt:
        return client.insert_features(body.events)

    @app.post("/features/as-of", response_model=list[FeatureValue])
    def as_of(body: FeatureRequest, client: Client) -> list[FeatureValue]:
        try:
            return client.get_features_as_of(**body.model_dump())
        except ValidationError:
            raise HTTPException(status_code=422, detail="invalid feature request") from None

    return app
