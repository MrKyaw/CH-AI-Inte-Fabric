# `src/ai_fabric/adapters/langchain.py`

Generated; edit the source or generator, then regenerate.

Purpose: the pinned LangChain vector-store contract.

SHA-256: `d14d3907fb6b949051fa443a73b28d19353420ab05299e330a13ca4e2797c0dc` · 110 source lines.

[Source](../../../../../src/ai_fabric/adapters/langchain.py) · [Walkthrough index](../../../index.md)

### Line 1

```text
"""LangChain's public VectorStore contract backed by a tenant-scoped SDK client."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from __future__ import annotations
```

Import `annotations` from `__future__`. At module initialization.

### Line 4

```text

```

Separate logical steps without changing execution.

### Line 5

```text
from collections.abc import Iterable
```

Import `Iterable` from `collections.abc`. At module initialization.

### Line 6

```text
from typing import Any
```

Import `Any` from `typing`. At module initialization.

### Line 7

```text
from uuid import uuid4
```

Import `uuid4` from `uuid`. At module initialization.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text
from langchain_core.documents import Document as LangChainDocument
```

Import `Document` from `langchain_core.documents`. At module initialization.

### Line 10

```text
from langchain_core.embeddings import Embeddings
```

Import `Embeddings` from `langchain_core.embeddings`. At module initialization.

### Line 11

```text
from langchain_core.vectorstores import VectorStore
```

Import `VectorStore` from `langchain_core.vectorstores`. At module initialization.

### Line 12

```text

```

Separate logical steps without changing execution.

### Line 13

```text
from ai_fabric.client import FabricClient
```

Import `FabricClient` from `ai_fabric.client`. At module initialization.

### Line 14

```text
from ai_fabric.types import Document
```

Import `Document` from `ai_fabric.types`. At module initialization.

### Line 15

```text

```

Separate logical steps without changing execution.

### Line 16

```text

```

Separate logical steps without changing execution.

### Line 17

```text
class FabricVectorStore(VectorStore):
```

Define `FabricVectorStore` with base contract `VectorStore`.

### Line 18

```text
    def __init__(self, client: FabricClient, embedding: Embeddings) -> None:
```

Define `__init__(self, client: FabricClient, embedding: Embeddings)` with return type `None`.

### Line 19

```text
        self._client = client
```

Set `self._client` from `client`. Within `__init__`.

### Line 20

```text
        self._embedding = embedding
```

Set `self._embedding` from `embedding`. Within `__init__`.

### Line 21

```text

```

Separate logical steps without changing execution.

### Line 22

```text
    @property
```

Apply a decorator to register or transform the following definition: `property`.

### Line 23

```text
    def embeddings(self) -> Embeddings:
```

Define `embeddings(self)` with return type `Embeddings`.

### Line 24

```text
        return self._embedding
```

Return `self._embedding` to the caller. Within `embeddings`.

### Line 25

```text

```

Separate logical steps without changing execution.

### Line 26

```text
    def add_texts(
```

Define `add_texts(self, texts: Iterable&#91;str&#93;, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, *, ids: list&#91;str&#93; | None=None, **kwargs: Any)` with return type `list&#91;str&#93;`.

### Line 27

```text
        self,
```

Define `add_texts(self, texts: Iterable&#91;str&#93;, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, *, ids: list&#91;str&#93; | None=None, **kwargs: Any)` with return type `list&#91;str&#93;`.

### Line 28

```text
        texts: Iterable[str],
```

Define `add_texts(self, texts: Iterable&#91;str&#93;, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, *, ids: list&#91;str&#93; | None=None, **kwargs: Any)` with return type `list&#91;str&#93;`.

### Line 29

```text
        metadatas: list[dict[str, Any]] | None = None,
```

Define `add_texts(self, texts: Iterable&#91;str&#93;, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, *, ids: list&#91;str&#93; | None=None, **kwargs: Any)` with return type `list&#91;str&#93;`.

### Line 30

```text
        *,
```

Define `add_texts(self, texts: Iterable&#91;str&#93;, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, *, ids: list&#91;str&#93; | None=None, **kwargs: Any)` with return type `list&#91;str&#93;`.

### Line 31

```text
        ids: list[str] | None = None,
```

Define `add_texts(self, texts: Iterable&#91;str&#93;, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, *, ids: list&#91;str&#93; | None=None, **kwargs: Any)` with return type `list&#91;str&#93;`.

### Line 32

```text
        **kwargs: Any,
```

Define `add_texts(self, texts: Iterable&#91;str&#93;, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, *, ids: list&#91;str&#93; | None=None, **kwargs: Any)` with return type `list&#91;str&#93;`.

### Line 33

```text
    ) -> list[str]:
```

Close the multi-line expression for the surrounding statement. Within `add_texts`.

### Line 34

```text
        if kwargs:
```

Select the branch using `kwargs`. Within `add_texts`.

### Line 35

```text
            raise ValueError("unsupported add_texts arguments")
```

Stop this path with `ValueError("unsupported add_texts arguments")`; preserve the failure rather than reporting success. Within `add_texts`.

### Line 36

```text
        materialized = list(texts)
```

Set `materialized` from `list(texts)`. Within `add_texts`.

### Line 37

```text
        identifiers = ids if ids is not None else [str(uuid4()) for _ in materialized]
```

Set `identifiers` from `ids if ids is not None else &#91;str(uuid4()) for _ in materialized&#93;`. Within `add_texts`.

### Line 38

```text
        metadata = metadatas if metadatas is not None else [{} for _ in materialized]
```

Set `metadata` from `metadatas if metadatas is not None else &#91;{} for _ in materialized&#93;`. Within `add_texts`.

### Line 39

```text
        if len(identifiers) != len(materialized) or len(metadata) != len(materialized):
```

Select the branch using `len(identifiers) != len(materialized) or len(metadata) != len(materialized)`. Within `add_texts`.

### Line 40

```text
            raise ValueError("texts, ids, and metadata must have matching lengths")
```

Stop this path with `ValueError("texts, ids, and metadata must have matching lengths")`; preserve the failure rather than reporting success. Within `add_texts`.

### Line 41

```text
        if not materialized:
```

Select the branch using `not materialized`. Within `add_texts`.

### Line 42

```text
            return []
```

Return `&#91;&#93;` to the caller. Within `add_texts`.

### Line 43

```text
        vectors = self._embedding.embed_documents(materialized)
```

Set `vectors` from `self._embedding.embed_documents(materialized)`. Within `add_texts`.

### Line 44

```text
        documents = [
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 45

```text
            Document(
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 46

```text
                tenant_id=self._client.config.tenant_id,
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 47

```text
                document_id=doc_id,
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 48

```text
                text=text,
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 49

```text
                embedding=vector,
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 50

```text
                model_version=self._client.config.model_version,
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 51

```text
                metadata=meta,
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 52

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `add_texts`.

### Line 53

```text
            for doc_id, text, vector, meta in zip(
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 54

```text
                identifiers, materialized, vectors, metadata, strict=True
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=doc_id,                 text=text,                 embedding=vector,                 model_version=self._client.config.model_version,                 metadata=meta,             )             for doc_id, text, vector, meta in zip(                 identifiers, materialized, vectors, metadata, strict=True             )         &#93;`. Within `add_texts`.

### Line 55

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `add_texts`.

### Line 56

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `add_texts`.

### Line 57

```text
        self._client.insert_documents(documents)
```

Evaluate `self._client.insert_documents(documents)` for its documented operation or side effect. Within `add_texts`.

### Line 58

```text
        return identifiers
```

Return `identifiers` to the caller. Within `add_texts`.

### Line 59

```text

```

Separate logical steps without changing execution.

### Line 60

```text
    def similarity_search(self, query: str, k: int = 4, **kwargs: Any) -> list[LangChainDocument]:
```

Define `similarity_search(self, query: str, k: int=4, **kwargs: Any)` with return type `list&#91;LangChainDocument&#93;`.

### Line 61

```text
        return [doc for doc, _ in self.similarity_search_with_score(query, k=k, **kwargs)]
```

Return `&#91;doc for doc, _ in self.similarity_search_with_score(query, k=k, **kwargs)&#93;` to the caller. Within `similarity_search`.

### Line 62

```text

```

Separate logical steps without changing execution.

### Line 63

```text
    def similarity_search_with_score(
```

Define `similarity_search_with_score(self, query: str, k: int=4, **kwargs: Any)` with return type `list&#91;tuple&#91;LangChainDocument, float&#93;&#93;`.

### Line 64

```text
        self, query: str, k: int = 4, **kwargs: Any
```

Define `similarity_search_with_score(self, query: str, k: int=4, **kwargs: Any)` with return type `list&#91;tuple&#91;LangChainDocument, float&#93;&#93;`.

### Line 65

```text
    ) -> list[tuple[LangChainDocument, float]]:
```

Close the multi-line expression for the surrounding statement. Within `similarity_search_with_score`.

### Line 66

```text
        filters = kwargs.pop("filter", None)
```

Set `filters` from `kwargs.pop("filter", None)`. Within `similarity_search_with_score`.

### Line 67

```text
        if kwargs:
```

Select the branch using `kwargs`. Within `similarity_search_with_score`.

### Line 68

```text
            raise ValueError("unsupported similarity_search arguments")
```

Stop this path with `ValueError("unsupported similarity_search arguments")`; preserve the failure rather than reporting success. Within `similarity_search_with_score`.

### Line 69

```text
        if filters is not None and (
```

Select the branch using `filters is not None and (             not isinstance(filters, dict)             or not all(                 isinstance(key, str) and isinstance(value, str) for key, value in filters.items()             )         )`. Within `similarity_search_with_score`.

### Line 70

```text
            not isinstance(filters, dict)
```

Select the branch using `filters is not None and (             not isinstance(filters, dict)             or not all(                 isinstance(key, str) and isinstance(value, str) for key, value in filters.items()             )         )`. Within `similarity_search_with_score`.

### Line 71

```text
            or not all(
```

Select the branch using `filters is not None and (             not isinstance(filters, dict)             or not all(                 isinstance(key, str) and isinstance(value, str) for key, value in filters.items()             )         )`. Within `similarity_search_with_score`.

### Line 72

```text
                isinstance(key, str) and isinstance(value, str) for key, value in filters.items()
```

Select the branch using `filters is not None and (             not isinstance(filters, dict)             or not all(                 isinstance(key, str) and isinstance(value, str) for key, value in filters.items()             )         )`. Within `similarity_search_with_score`.

### Line 73

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `similarity_search_with_score`.

### Line 74

```text
        ):
```

Close the multi-line expression for the surrounding statement. Within `similarity_search_with_score`.

### Line 75

```text
            raise ValueError("filter must map string metadata keys to string values")
```

Stop this path with `ValueError("filter must map string metadata keys to string values")`; preserve the failure rather than reporting success. Within `similarity_search_with_score`.

### Line 76

```text
        hits = self._client.search_vectors(
```

Set `hits` from `self._client.search_vectors(             self._embedding.embed_query(query), k=k, metadata=filters         )`. Within `similarity_search_with_score`.

### Line 77

```text
            self._embedding.embed_query(query), k=k, metadata=filters
```

Set `hits` from `self._client.search_vectors(             self._embedding.embed_query(query), k=k, metadata=filters         )`. Within `similarity_search_with_score`.

### Line 78

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `similarity_search_with_score`.

### Line 79

```text
        return [
```

Return `&#91;             (                 LangChainDocument(                     id=hit.document.document_id,                     page_content=hit.document.text,                     metadata=dict(hit.document.metadata),                 ),                 hit.score,             )             for hit in hits         &#93;` to the caller. Within `similarity_search_with_score`.

### Line 80

```text
            (
```

Return `&#91;             (                 LangChainDocument(                     id=hit.document.document_id,                     page_content=hit.document.text,                     metadata=dict(hit.document.metadata),                 ),                 hit.score,             )             for hit in hits         &#93;` to the caller. Within `similarity_search_with_score`.

### Line 81

```text
                LangChainDocument(
```

Return `&#91;             (                 LangChainDocument(                     id=hit.document.document_id,                     page_content=hit.document.text,                     metadata=dict(hit.document.metadata),                 ),                 hit.score,             )             for hit in hits         &#93;` to the caller. Within `similarity_search_with_score`.

### Line 82

```text
                    id=hit.document.document_id,
```

Return `&#91;             (                 LangChainDocument(                     id=hit.document.document_id,                     page_content=hit.document.text,                     metadata=dict(hit.document.metadata),                 ),                 hit.score,             )             for hit in hits         &#93;` to the caller. Within `similarity_search_with_score`.

### Line 83

```text
                    page_content=hit.document.text,
```

Return `&#91;             (                 LangChainDocument(                     id=hit.document.document_id,                     page_content=hit.document.text,                     metadata=dict(hit.document.metadata),                 ),                 hit.score,             )             for hit in hits         &#93;` to the caller. Within `similarity_search_with_score`.

### Line 84

```text
                    metadata=dict(hit.document.metadata),
```

Return `&#91;             (                 LangChainDocument(                     id=hit.document.document_id,                     page_content=hit.document.text,                     metadata=dict(hit.document.metadata),                 ),                 hit.score,             )             for hit in hits         &#93;` to the caller. Within `similarity_search_with_score`.

### Line 85

```text
                ),
```

Close the multi-line expression for the surrounding statement. Within `similarity_search_with_score`.

### Line 86

```text
                hit.score,
```

Return `&#91;             (                 LangChainDocument(                     id=hit.document.document_id,                     page_content=hit.document.text,                     metadata=dict(hit.document.metadata),                 ),                 hit.score,             )             for hit in hits         &#93;` to the caller. Within `similarity_search_with_score`.

### Line 87

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `similarity_search_with_score`.

### Line 88

```text
            for hit in hits
```

Return `&#91;             (                 LangChainDocument(                     id=hit.document.document_id,                     page_content=hit.document.text,                     metadata=dict(hit.document.metadata),                 ),                 hit.score,             )             for hit in hits         &#93;` to the caller. Within `similarity_search_with_score`.

### Line 89

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `similarity_search_with_score`.

### Line 90

```text

```

Separate logical steps without changing execution.

### Line 91

```text
    def delete(self, ids: list[str] | None = None, **kwargs: Any) -> bool:
```

Define `delete(self, ids: list&#91;str&#93; | None=None, **kwargs: Any)` with return type `bool`.

### Line 92

```text
        if ids is None or kwargs:
```

Select the branch using `ids is None or kwargs`. Within `delete`.

### Line 93

```text
            raise ValueError("delete requires explicit ids and no additional arguments")
```

Stop this path with `ValueError("delete requires explicit ids and no additional arguments")`; preserve the failure rather than reporting success. Within `delete`.

### Line 94

```text
        self._client.delete_documents(ids)
```

Evaluate `self._client.delete_documents(ids)` for its documented operation or side effect. Within `delete`.

### Line 95

```text
        return True
```

Return `True` to the caller. Within `delete`.

### Line 96

```text

```

Separate logical steps without changing execution.

### Line 97

```text
    @classmethod
```

Apply a decorator to register or transform the following definition: `classmethod`.

### Line 98

```text
    def from_texts(
```

Define `from_texts(cls, texts: list&#91;str&#93;, embedding: Embeddings, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, **kwargs: Any)` with return type `FabricVectorStore`.

### Line 99

```text
        cls,
```

Define `from_texts(cls, texts: list&#91;str&#93;, embedding: Embeddings, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, **kwargs: Any)` with return type `FabricVectorStore`.

### Line 100

```text
        texts: list[str],
```

Define `from_texts(cls, texts: list&#91;str&#93;, embedding: Embeddings, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, **kwargs: Any)` with return type `FabricVectorStore`.

### Line 101

```text
        embedding: Embeddings,
```

Define `from_texts(cls, texts: list&#91;str&#93;, embedding: Embeddings, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, **kwargs: Any)` with return type `FabricVectorStore`.

### Line 102

```text
        metadatas: list[dict[str, Any]] | None = None,
```

Define `from_texts(cls, texts: list&#91;str&#93;, embedding: Embeddings, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, **kwargs: Any)` with return type `FabricVectorStore`.

### Line 103

```text
        **kwargs: Any,
```

Define `from_texts(cls, texts: list&#91;str&#93;, embedding: Embeddings, metadatas: list&#91;dict&#91;str, Any&#93;&#93; | None=None, **kwargs: Any)` with return type `FabricVectorStore`.

### Line 104

```text
    ) -> FabricVectorStore:
```

Close the multi-line expression for the surrounding statement. Within `from_texts`.

### Line 105

```text
        client = kwargs.pop("client", None)
```

Set `client` from `kwargs.pop("client", None)`. Within `from_texts`.

### Line 106

```text
        if not isinstance(client, FabricClient):
```

Select the branch using `not isinstance(client, FabricClient)`. Within `from_texts`.

### Line 107

```text
            raise ValueError("from_texts requires an explicit FabricClient")
```

Stop this path with `ValueError("from_texts requires an explicit FabricClient")`; preserve the failure rather than reporting success. Within `from_texts`.

### Line 108

```text
        store = cls(client, embedding)
```

Set `store` from `cls(client, embedding)`. Within `from_texts`.

### Line 109

```text
        store.add_texts(texts, metadatas=metadatas, **kwargs)
```

Evaluate `store.add_texts(texts, metadatas=metadatas, **kwargs)` for its documented operation or side effect. Within `from_texts`.

### Line 110

```text
        return store
```

Return `store` to the caller. Within `from_texts`.
