# `src/ai_fabric/api.py`

Generated; edit the source or generator, then regenerate.

Purpose: HTTP validation and server-controlled tenant identity.

SHA-256: `0b1c37dbbf4608eadf821599cbcc68686703a1cde9ad050cdef3bbfa0669a677` · 144 source lines.

[Source](../../../../src/ai_fabric/api.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Constrained HTTP API; bearer credentials bind tenant scope on the server."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import hmac
```

Load dependencies: `hmac`. At module initialization.

### Line 4

```text
import json
```

Load dependencies: `json`. At module initialization.

### Line 5

```text
import os
```

Load dependencies: `os`. At module initialization.

### Line 6

```text
from collections.abc import Iterator
```

Import `Iterator` from `collections.abc`. At module initialization.

### Line 7

```text
from datetime import datetime
```

Import `datetime` from `datetime`. At module initialization.

### Line 8

```text
from threading import BoundedSemaphore
```

Import `BoundedSemaphore` from `threading`. At module initialization.

### Line 9

```text
from typing import Annotated
```

Import `Annotated` from `typing`. At module initialization.

### Line 10

```text

```

Separate logical steps without changing execution.

### Line 11

```text
from fastapi import Depends, FastAPI, Header, HTTPException, Request
```

Import `Depends, FastAPI, Header, HTTPException, Request` from `fastapi`. At module initialization.

### Line 12

```text
from fastapi.exceptions import RequestValidationError
```

Import `RequestValidationError` from `fastapi.exceptions`. At module initialization.

### Line 13

```text
from fastapi.responses import JSONResponse
```

Import `JSONResponse` from `fastapi.responses`. At module initialization.

### Line 14

```text
from pydantic import Field, ValidationError
```

Import `Field, ValidationError` from `pydantic`. At module initialization.

### Line 15

```text

```

Separate logical steps without changing execution.

### Line 16

```text
from ai_fabric import FabricClient, FabricConfig, FabricError
```

Import `FabricClient, FabricConfig, FabricError` from `ai_fabric`. At module initialization.

### Line 17

```text
from ai_fabric.errors import TenantError
```

Import `TenantError` from `ai_fabric.errors`. At module initialization.

### Line 18

```text
from ai_fabric.http_limits import RequestSizeLimit
```

Import `RequestSizeLimit` from `ai_fabric.http_limits`. At module initialization.

### Line 19

```text
from ai_fabric.types import (
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, RagAnswer, Record, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 20

```text
    Document,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, RagAnswer, Record, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 21

```text
    FeatureEvent,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, RagAnswer, Record, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 22

```text
    FeatureValue,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, RagAnswer, Record, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 23

```text
    InsertReceipt,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, RagAnswer, Record, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 24

```text
    RagAnswer,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, RagAnswer, Record, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 25

```text
    Record,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, RagAnswer, Record, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 26

```text
    SearchHit,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, RagAnswer, Record, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 27

```text
)
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 28

```text

```

Separate logical steps without changing execution.

### Line 29

```text

```

Separate logical steps without changing execution.

### Line 30

```text
class SearchRequest(Record):
```

Define `SearchRequest` with base contract `Record`.

### Line 31

```text
    embedding: list[float] = Field(min_length=1, max_length=4096)
```

Declare `embedding` as `list&#91;float&#93;` with `Field(min_length=1, max_length=4096)`. Within `SearchRequest`.

### Line 32

```text
    k: int = Field(default=5, ge=1, le=100)
```

Declare `k` as `int` with `Field(default=5, ge=1, le=100)`. Within `SearchRequest`.

### Line 33

```text
    metadata: dict[str, str] = Field(default_factory=dict)
```

Declare `metadata` as `dict&#91;str, str&#93;` with `Field(default_factory=dict)`. Within `SearchRequest`.

### Line 34

```text

```

Separate logical steps without changing execution.

### Line 35

```text

```

Separate logical steps without changing execution.

### Line 36

```text
class DocumentBatch(Record):
```

Define `DocumentBatch` with base contract `Record`.

### Line 37

```text
    documents: list[Document] = Field(min_length=1, max_length=1000)
```

Declare `documents` as `list&#91;Document&#93;` with `Field(min_length=1, max_length=1000)`. Within `DocumentBatch`.

### Line 38

```text

```

Separate logical steps without changing execution.

### Line 39

```text

```

Separate logical steps without changing execution.

### Line 40

```text
class FeatureBatch(Record):
```

Define `FeatureBatch` with base contract `Record`.

### Line 41

```text
    events: list[FeatureEvent] = Field(min_length=1, max_length=1000)
```

Declare `events` as `list&#91;FeatureEvent&#93;` with `Field(min_length=1, max_length=1000)`. Within `FeatureBatch`.

### Line 42

```text

```

Separate logical steps without changing execution.

### Line 43

```text

```

Separate logical steps without changing execution.

### Line 44

```text
class FeatureRequest(Record):
```

Define `FeatureRequest` with base contract `Record`.

### Line 45

```text
    entity_id: str = Field(min_length=1)
```

Declare `entity_id` as `str` with `Field(min_length=1)`. Within `FeatureRequest`.

### Line 46

```text
    names: list[str] = Field(min_length=1, max_length=100)
```

Declare `names` as `list&#91;str&#93;` with `Field(min_length=1, max_length=100)`. Within `FeatureRequest`.

### Line 47

```text
    at: datetime
```

Declare `at` as `datetime` with `no value`. Within `FeatureRequest`.

### Line 48

```text
    available_at: datetime | None = None
```

Declare `available_at` as `datetime | None` with `None`. Within `FeatureRequest`.

### Line 49

```text
    max_age_seconds: float | None = Field(default=None, ge=0)
```

Declare `max_age_seconds` as `float | None` with `Field(default=None, ge=0)`. Within `FeatureRequest`.

### Line 50

```text

```

Separate logical steps without changing execution.

### Line 51

```text

```

Separate logical steps without changing execution.

### Line 52

```text
def create_app(
```

Define `create_app(config: FabricConfig | None=None, *, tokens: dict&#91;str, str&#93; | None=None)` with return type `FastAPI`.

### Line 53

```text
    config: FabricConfig | None = None, *, tokens: dict[str, str] | None = None
```

Define `create_app(config: FabricConfig | None=None, *, tokens: dict&#91;str, str&#93; | None=None)` with return type `FastAPI`.

### Line 54

```text
) -> FastAPI:
```

Close the multi-line expression for the surrounding statement. Within `create_app`.

### Line 55

```text
    settings = config or FabricConfig.from_env()
```

Set `settings` from `config or FabricConfig.from_env()`. Within `create_app`.

### Line 56

```text
    credentials = (
```

Set `credentials` from `tokens if tokens is not None else json.loads(os.environ.get("FABRIC_API_TOKENS", "{}"))`. Within `create_app`.

### Line 57

```text
        tokens if tokens is not None else json.loads(os.environ.get("FABRIC_API_TOKENS", "{}"))
```

Set `credentials` from `tokens if tokens is not None else json.loads(os.environ.get("FABRIC_API_TOKENS", "{}"))`. Within `create_app`.

### Line 58

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `create_app`.

### Line 59

```text
    if not isinstance(credentials, dict) or not all(
```

Select the branch using `not isinstance(credentials, dict) or not all(         isinstance(key, str) and len(key) >= 16 and isinstance(value, str) and value         for key, value in credentials.items()     )`. Within `create_app`.

### Line 60

```text
        isinstance(key, str) and len(key) >= 16 and isinstance(value, str) and value
```

Select the branch using `not isinstance(credentials, dict) or not all(         isinstance(key, str) and len(key) >= 16 and isinstance(value, str) and value         for key, value in credentials.items()     )`. Within `create_app`.

### Line 61

```text
        for key, value in credentials.items()
```

Select the branch using `not isinstance(credentials, dict) or not all(         isinstance(key, str) and len(key) >= 16 and isinstance(value, str) and value         for key, value in credentials.items()     )`. Within `create_app`.

### Line 62

```text
    ):
```

Close the multi-line expression for the surrounding statement. Within `create_app`.

### Line 63

```text
        raise ValueError("API credentials must map tokens of at least 16 characters to tenants")
```

Stop this path with `ValueError("API credentials must map tokens of at least 16 characters to tenants")`; preserve the failure rather than reporting success. Within `create_app`.

### Line 64

```text
    app = FastAPI(title="AI Integration Fabric", version="0.1.0")
```

Set `app` from `FastAPI(title="AI Integration Fabric", version="0.1.0")`. Within `create_app`.

### Line 65

```text

```

Separate logical steps without changing execution.

### Line 66

```text
    app.add_middleware(RequestSizeLimit)
```

Evaluate `app.add_middleware(RequestSizeLimit)` for its documented operation or side effect. Within `create_app`.

### Line 67

```text
    admission = BoundedSemaphore(settings.max_concurrency)
```

Set `admission` from `BoundedSemaphore(settings.max_concurrency)`. Within `create_app`.

### Line 68

```text

```

Separate logical steps without changing execution.

### Line 69

```text
    @app.exception_handler(FabricError)
```

Apply a decorator to register or transform the following definition: `app.exception_handler(FabricError)`.

### Line 70

```text
    async def fabric_error(_: Request, exc: FabricError) -> JSONResponse:
```

Define asynchronous `fabric_error(_: Request, exc: FabricError)` with return type `JSONResponse`.

### Line 71

```text
        return JSONResponse(
```

Return `JSONResponse(             status_code=403 if isinstance(exc, TenantError) else 503,             content={"detail": str(exc), "query_id": exc.query_id},         )` to the caller. Within `fabric_error`.

### Line 72

```text
            status_code=403 if isinstance(exc, TenantError) else 503,
```

Return `JSONResponse(             status_code=403 if isinstance(exc, TenantError) else 503,             content={"detail": str(exc), "query_id": exc.query_id},         )` to the caller. Within `fabric_error`.

### Line 73

```text
            content={"detail": str(exc), "query_id": exc.query_id},
```

Return `JSONResponse(             status_code=403 if isinstance(exc, TenantError) else 503,             content={"detail": str(exc), "query_id": exc.query_id},         )` to the caller. Within `fabric_error`.

### Line 74

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `fabric_error`.

### Line 75

```text

```

Separate logical steps without changing execution.

### Line 76

```text
    @app.exception_handler(RequestValidationError)
```

Apply a decorator to register or transform the following definition: `app.exception_handler(RequestValidationError)`.

### Line 77

```text
    async def invalid_body(_: Request, exc: RequestValidationError) -> JSONResponse:
```

Define asynchronous `invalid_body(_: Request, exc: RequestValidationError)` with return type `JSONResponse`.

### Line 78

```text
        return JSONResponse(status_code=422, content={"detail": "invalid request body"})
```

Return `JSONResponse(status_code=422, content={"detail": "invalid request body"})` to the caller. Within `invalid_body`.

### Line 79

```text

```

Separate logical steps without changing execution.

### Line 80

```text
    @app.exception_handler(ValueError)
```

Apply a decorator to register or transform the following definition: `app.exception_handler(ValueError)`.

### Line 81

```text
    async def bad_value(_: Request, exc: ValueError) -> JSONResponse:
```

Define asynchronous `bad_value(_: Request, exc: ValueError)` with return type `JSONResponse`.

### Line 82

```text
        # Validation details may contain user text, so return a fixed boundary message.
```

Record the implementation rationale or boundary: Validation details may contain user text, so return a fixed boundary message.

### Line 83

```text
        return JSONResponse(status_code=422, content={"detail": "invalid scoped operation"})
```

Return `JSONResponse(status_code=422, content={"detail": "invalid scoped operation"})` to the caller. Within `bad_value`.

### Line 84

```text

```

Separate logical steps without changing execution.

### Line 85

```text
    def scoped_client(
```

Define `scoped_client(authorization: Annotated&#91;str | None, Header()&#93;=None)` with return type `Iterator&#91;FabricClient&#93;`.

### Line 86

```text
        authorization: Annotated[str | None, Header()] = None,
```

Define `scoped_client(authorization: Annotated&#91;str | None, Header()&#93;=None)` with return type `Iterator&#91;FabricClient&#93;`.

### Line 87

```text
    ) -> Iterator[FabricClient]:
```

Close the multi-line expression for the surrounding statement. Within `scoped_client`.

### Line 88

```text
        token = (authorization or "").removeprefix("Bearer ")
```

Set `token` from `(authorization or "").removeprefix("Bearer ")`. Within `scoped_client`.

### Line 89

```text
        tenant = next(
```

Set `tenant` from `next(             (                 value                 for key, value in credentials.items()                 if hmac.compare_digest(key.encode(), token.encode())             ),             None,         )`. Within `scoped_client`.

### Line 90

```text
            (
```

Set `tenant` from `next(             (                 value                 for key, value in credentials.items()                 if hmac.compare_digest(key.encode(), token.encode())             ),             None,         )`. Within `scoped_client`.

### Line 91

```text
                value
```

Set `tenant` from `next(             (                 value                 for key, value in credentials.items()                 if hmac.compare_digest(key.encode(), token.encode())             ),             None,         )`. Within `scoped_client`.

### Line 92

```text
                for key, value in credentials.items()
```

Set `tenant` from `next(             (                 value                 for key, value in credentials.items()                 if hmac.compare_digest(key.encode(), token.encode())             ),             None,         )`. Within `scoped_client`.

### Line 93

```text
                if hmac.compare_digest(key.encode(), token.encode())
```

Set `tenant` from `next(             (                 value                 for key, value in credentials.items()                 if hmac.compare_digest(key.encode(), token.encode())             ),             None,         )`. Within `scoped_client`.

### Line 94

```text
            ),
```

Close the multi-line expression for the surrounding statement. Within `scoped_client`.

### Line 95

```text
            None,
```

Set `tenant` from `next(             (                 value                 for key, value in credentials.items()                 if hmac.compare_digest(key.encode(), token.encode())             ),             None,         )`. Within `scoped_client`.

### Line 96

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `scoped_client`.

### Line 97

```text
        if not tenant or not (authorization or "").startswith("Bearer "):
```

Select the branch using `not tenant or not (authorization or "").startswith("Bearer ")`. Within `scoped_client`.

### Line 98

```text
            raise HTTPException(status_code=401, detail="valid bearer credential required")
```

Stop this path with `HTTPException(status_code=401, detail="valid bearer credential required")`; preserve the failure rather than reporting success. Within `scoped_client`.

### Line 99

```text
        if not admission.acquire(blocking=False):
```

Select the branch using `not admission.acquire(blocking=False)`. Within `scoped_client`.

### Line 100

```text
            raise HTTPException(status_code=503, detail="request capacity exhausted")
```

Stop this path with `HTTPException(status_code=503, detail="request capacity exhausted")`; preserve the failure rather than reporting success. Within `scoped_client`.

### Line 101

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `scoped_client`.

### Line 102

```text
            scoped = settings.model_copy(update={"tenant_id": tenant})
```

Set `scoped` from `settings.model_copy(update={"tenant_id": tenant})`. Within `scoped_client`.

### Line 103

```text
            with FabricClient(scoped) as client:
```

Enter resource context `FabricClient(scoped)` and run its cleanup on exit. Within `scoped_client`.

### Line 104

```text
                yield client
```

Evaluate `yield client` for its documented operation or side effect. Within `scoped_client`.

### Line 105

```text
        finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `scoped_client`.

### Line 106

```text
            admission.release()
```

Evaluate `admission.release()` for its documented operation or side effect. Within `scoped_client`.

### Line 107

```text

```

Separate logical steps without changing execution.

### Line 108

```text
    Client = Annotated[FabricClient, Depends(scoped_client)]
```

Set `Client` from `Annotated&#91;FabricClient, Depends(scoped_client)&#93;`. Within `create_app`.

### Line 109

```text

```

Separate logical steps without changing execution.

### Line 110

```text
    @app.get("/health")
```

Apply a decorator to register or transform the following definition: `app.get("/health")`.

### Line 111

```text
    def health() -> dict[str, str]:
```

Define `health()` with return type `dict&#91;str, str&#93;`.

### Line 112

```text
        return {"status": "ok"}
```

Return `{"status": "ok"}` to the caller. Within `health`.

### Line 113

```text

```

Separate logical steps without changing execution.

### Line 114

```text
    @app.get("/ready")
```

Apply a decorator to register or transform the following definition: `app.get("/ready")`.

### Line 115

```text
    def ready(client: Client) -> dict[str, str]:
```

Define `ready(client: Client)` with return type `dict&#91;str, str&#93;`.

### Line 116

```text
        client.query("SELECT 1")
```

Evaluate `client.query("SELECT 1")` for its documented operation or side effect. Within `ready`.

### Line 117

```text
        return {"status": "ready"}
```

Return `{"status": "ready"}` to the caller. Within `ready`.

### Line 118

```text

```

Separate logical steps without changing execution.

### Line 119

```text
    @app.post("/documents", response_model=InsertReceipt)
```

Apply a decorator to register or transform the following definition: `app.post("/documents", response_model=InsertReceipt)`.

### Line 120

```text
    def documents(body: DocumentBatch, client: Client) -> InsertReceipt:
```

Define `documents(body: DocumentBatch, client: Client)` with return type `InsertReceipt`.

### Line 121

```text
        return client.insert_documents(body.documents)
```

Return `client.insert_documents(body.documents)` to the caller. Within `documents`.

### Line 122

```text

```

Separate logical steps without changing execution.

### Line 123

```text
    @app.post("/search", response_model=list[SearchHit])
```

Apply a decorator to register or transform the following definition: `app.post("/search", response_model=list&#91;SearchHit&#93;)`.

### Line 124

```text
    def search(body: SearchRequest, client: Client) -> list[SearchHit]:
```

Define `search(body: SearchRequest, client: Client)` with return type `list&#91;SearchHit&#93;`.

### Line 125

```text
        return client.search_vectors(body.embedding, k=body.k, metadata=body.metadata)
```

Return `client.search_vectors(body.embedding, k=body.k, metadata=body.metadata)` to the caller. Within `search`.

### Line 126

```text

```

Separate logical steps without changing execution.

### Line 127

```text
    @app.post("/rag", response_model=RagAnswer)
```

Apply a decorator to register or transform the following definition: `app.post("/rag", response_model=RagAnswer)`.

### Line 128

```text
    def rag(body: SearchRequest, client: Client) -> RagAnswer:
```

Define `rag(body: SearchRequest, client: Client)` with return type `RagAnswer`.

### Line 129

```text
        from ai_fabric.rag import ExtractiveRag
```

Import `ExtractiveRag` from `ai_fabric.rag`. Within `rag`.

### Line 130

```text

```

Separate logical steps without changing execution.

### Line 131

```text
        return ExtractiveRag(client).answer(body.embedding, k=body.k, metadata=body.metadata)
```

Return `ExtractiveRag(client).answer(body.embedding, k=body.k, metadata=body.metadata)` to the caller. Within `rag`.

### Line 132

```text

```

Separate logical steps without changing execution.

### Line 133

```text
    @app.post("/features", response_model=InsertReceipt)
```

Apply a decorator to register or transform the following definition: `app.post("/features", response_model=InsertReceipt)`.

### Line 134

```text
    def features(body: FeatureBatch, client: Client) -> InsertReceipt:
```

Define `features(body: FeatureBatch, client: Client)` with return type `InsertReceipt`.

### Line 135

```text
        return client.insert_features(body.events)
```

Return `client.insert_features(body.events)` to the caller. Within `features`.

### Line 136

```text

```

Separate logical steps without changing execution.

### Line 137

```text
    @app.post("/features/as-of", response_model=list[FeatureValue])
```

Apply a decorator to register or transform the following definition: `app.post("/features/as-of", response_model=list&#91;FeatureValue&#93;)`.

### Line 138

```text
    def as_of(body: FeatureRequest, client: Client) -> list[FeatureValue]:
```

Define `as_of(body: FeatureRequest, client: Client)` with return type `list&#91;FeatureValue&#93;`.

### Line 139

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `as_of`.

### Line 140

```text
            return client.get_features_as_of(**body.model_dump())
```

Return `client.get_features_as_of(**body.model_dump())` to the caller. Within `as_of`.

### Line 141

```text
        except ValidationError:
```

Handle `ValidationError` failures in the bounded recovery path. Within `as_of`.

### Line 142

```text
            raise HTTPException(status_code=422, detail="invalid feature request") from None
```

Stop this path with `HTTPException(status_code=422, detail="invalid feature request")`; preserve the failure rather than reporting success. Within `as_of`.

### Line 143

```text

```

Separate logical steps without changing execution.

### Line 144

```text
    return app
```

Return `app` to the caller. Within `create_app`.
