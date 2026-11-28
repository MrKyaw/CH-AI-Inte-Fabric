"""LangChain's public VectorStore contract backed by a tenant-scoped SDK client."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any
from uuid import uuid4

from langchain_core.documents import Document as LangChainDocument
from langchain_core.embeddings import Embeddings
from langchain_core.vectorstores import VectorStore

from ai_fabric.client import FabricClient
from ai_fabric.types import Document


class FabricVectorStore(VectorStore):
    def __init__(self, client: FabricClient, embedding: Embeddings) -> None:
        self._client = client
        self._embedding = embedding

    @property
    def embeddings(self) -> Embeddings:
        return self._embedding

    def add_texts(
        self,
        texts: Iterable[str],
        metadatas: list[dict[str, Any]] | None = None,
        *,
        ids: list[str] | None = None,
        **kwargs: Any,
    ) -> list[str]:
        if kwargs:
            raise ValueError("unsupported add_texts arguments")
        materialized = list(texts)
        identifiers = ids if ids is not None else [str(uuid4()) for _ in materialized]
        metadata = metadatas if metadatas is not None else [{} for _ in materialized]
        if len(identifiers) != len(materialized) or len(metadata) != len(materialized):
            raise ValueError("texts, ids, and metadata must have matching lengths")
        if not materialized:
            return []
        vectors = self._embedding.embed_documents(materialized)
        documents = [
            Document(
                tenant_id=self._client.config.tenant_id,
                document_id=doc_id,
                text=text,
                embedding=vector,
                model_version=self._client.config.model_version,
                metadata=meta,
            )
            for doc_id, text, vector, meta in zip(
                identifiers, materialized, vectors, metadata, strict=True
            )
        ]
        self._client.insert_documents(documents)
        return identifiers

    def similarity_search(self, query: str, k: int = 4, **kwargs: Any) -> list[LangChainDocument]:
        return [doc for doc, _ in self.similarity_search_with_score(query, k=k, **kwargs)]

    def similarity_search_with_score(
        self, query: str, k: int = 4, **kwargs: Any
    ) -> list[tuple[LangChainDocument, float]]:
        filters = kwargs.pop("filter", None)
        if kwargs:
            raise ValueError("unsupported similarity_search arguments")
        if filters is not None and (
            not isinstance(filters, dict)
            or not all(
                isinstance(key, str) and isinstance(value, str) for key, value in filters.items()
            )
        ):
            raise ValueError("filter must map string metadata keys to string values")
        hits = self._client.search_vectors(
            self._embedding.embed_query(query), k=k, metadata=filters
        )
        return [
            (
                LangChainDocument(
                    id=hit.document.document_id,
                    page_content=hit.document.text,
                    metadata=dict(hit.document.metadata),
                ),
                hit.score,
            )
            for hit in hits
        ]

    def delete(self, ids: list[str] | None = None, **kwargs: Any) -> bool:
        if ids is None or kwargs:
            raise ValueError("delete requires explicit ids and no additional arguments")
        self._client.delete_documents(ids)
        return True

    @classmethod
    def from_texts(
        cls,
        texts: list[str],
        embedding: Embeddings,
        metadatas: list[dict[str, Any]] | None = None,
        **kwargs: Any,
    ) -> FabricVectorStore:
        client = kwargs.pop("client", None)
        if not isinstance(client, FabricClient):
            raise ValueError("from_texts requires an explicit FabricClient")
        store = cls(client, embedding)
        store.add_texts(texts, metadatas=metadatas, **kwargs)
        return store
