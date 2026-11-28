"""LlamaIndex public vector-store adapter without private upstream inheritance."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from llama_index.core.schema import BaseNode, NodeRelationship, RelatedNodeInfo, TextNode
from llama_index.core.vector_stores.types import (
    BasePydanticVectorStore,
    FilterCondition,
    FilterOperator,
    MetadataFilter,
    MetadataFilters,
    VectorStoreQuery,
    VectorStoreQueryMode,
    VectorStoreQueryResult,
)
from pydantic import PrivateAttr

from ai_fabric.client import FabricClient
from ai_fabric.types import Document


class FabricVectorStore(BasePydanticVectorStore):
    stores_text: bool = True
    is_embedding_query: bool = True
    _client: FabricClient = PrivateAttr()

    def __init__(self, client: FabricClient, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._client = client

    @property
    def client(self) -> FabricClient:
        return self._client

    def add(self, nodes: Sequence[BaseNode], **add_kwargs: Any) -> list[str]:
        if add_kwargs:
            raise ValueError("unsupported add arguments")
        documents = [
            Document(
                tenant_id=self._client.config.tenant_id,
                document_id=node.node_id,
                text=node.get_content(),
                embedding=node.get_embedding(),
                model_version=self._client.config.model_version,
                metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},
            )
            for node in nodes
        ]
        self._client.insert_documents(documents)
        return [node.node_id for node in nodes]

    def delete(self, ref_doc_id: str, **delete_kwargs: Any) -> None:
        if delete_kwargs:
            raise ValueError("unsupported delete arguments")
        rows = self._client.query(
            "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "
            "AND model_version = {model:String} AND metadata[{key:String}] = {ref:String}",
            {
                "tenant": self._client.config.tenant_id,
                "model": self._client.config.model_version,
                "key": "__ref_doc_id",
                "ref": ref_doc_id,
            },
        ).rows
        self._client.delete_documents([str(row[0]) for row in rows])

    def delete_nodes(
        self,
        node_ids: list[str] | None = None,
        filters: MetadataFilters | None = None,
        **delete_kwargs: Any,
    ) -> None:
        if node_ids is None or filters is not None or delete_kwargs:
            raise ValueError("delete_nodes requires explicit node IDs without filters")
        self._client.delete_documents(node_ids)

    def query(self, query: VectorStoreQuery, **kwargs: Any) -> VectorStoreQueryResult:
        if kwargs or query.mode != VectorStoreQueryMode.DEFAULT:
            raise ValueError("only default dense-vector search is supported")
        if (
            query.doc_ids is not None
            or query.node_ids is not None
            or any(
                value is not None
                for value in (
                    query.alpha,
                    query.output_fields,
                    query.embedding_field,
                    query.mmr_threshold,
                    query.sparse_top_k,
                    query.hybrid_top_k,
                )
            )
        ):
            raise ValueError("document, node, and hybrid query controls are unsupported")
        if query.query_embedding is None:
            raise ValueError("query_embedding is required")
        metadata: dict[str, str] = {}
        if query.filters is not None:
            if query.filters.condition != FilterCondition.AND:
                raise ValueError("only AND metadata filters are supported")
            for item in query.filters.filters:
                if not isinstance(item, MetadataFilter) or item.operator != FilterOperator.EQ:
                    raise ValueError("only flat equality metadata filters are supported")
                if not isinstance(item.value, str):
                    raise ValueError("metadata values must be strings")
                if item.key in metadata:
                    raise ValueError("duplicate metadata filter keys are unsupported")
                metadata[item.key] = item.value
        hits = self._client.search_vectors(
            query.query_embedding, k=query.similarity_top_k, metadata=metadata or None
        )
        return VectorStoreQueryResult(
            nodes=[
                TextNode(
                    id_=hit.document.document_id,
                    text=hit.document.text,
                    embedding=hit.document.embedding,
                    metadata={
                        k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"
                    },
                    relationships={
                        NodeRelationship.SOURCE: RelatedNodeInfo(
                            node_id=hit.document.metadata.get(
                                "__ref_doc_id", hit.document.document_id
                            )
                        )
                    },
                )
                for hit in hits
            ],
            similarities=[hit.score for hit in hits],
            ids=[hit.document.document_id for hit in hits],
        )
