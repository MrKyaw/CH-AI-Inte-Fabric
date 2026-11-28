"""Exercise pinned framework public contracts against the real database fixture."""

from uuid import uuid4

import pytest
from langchain_core.embeddings import Embeddings
from llama_index.core.schema import NodeRelationship, RelatedNodeInfo, TextNode
from llama_index.core.vector_stores.types import (
    FilterCondition,
    FilterOperator,
    MetadataFilter,
    MetadataFilters,
    VectorStoreQuery,
    VectorStoreQueryMode,
)

from ai_fabric import FabricClient
from ai_fabric.adapters.langchain import FabricVectorStore as LangChainStore
from ai_fabric.adapters.llamaindex import FabricVectorStore as LlamaStore


class TestEmbeddings(Embeddings):
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self.embed_query(text) for text in texts]

    def embed_query(self, text: str) -> list[float]:
        return [1.0, 0.0, 0.0] if "alpha" in text else [0.0, 1.0, 0.0]


@pytest.mark.integration
def test_langchain_roundtrip_retriever_and_delete(client: FabricClient) -> None:
    source = str(uuid4())
    identifiers = [str(uuid4()), str(uuid4())]
    store = LangChainStore.from_texts(
        ["alpha document", "beta document"],
        TestEmbeddings(),
        metadatas=[{"source": source}, {"source": source}],
        client=client,
        ids=identifiers,
    )
    assert store.embeddings is not None
    docs = store.as_retriever(search_kwargs={"k": 1, "filter": {"source": source}}).invoke("alpha")
    assert docs[0].id == identifiers[0]
    assert docs[0].page_content == "alpha document"
    assert docs[0].metadata == {"source": source}
    scored = store.similarity_search_with_score("alpha", k=2, filter={"source": source})
    assert scored[0][1] == pytest.approx(1.0)
    assert scored[1][1] == pytest.approx(0.0)
    assert store.delete(ids=identifiers)
    assert store.similarity_search("alpha", filter={"source": source}) == []


def test_langchain_rejects_unsupported_controls(client: FabricClient) -> None:
    store = LangChainStore(client, TestEmbeddings())
    assert store.add_texts([]) == []
    with pytest.raises(ValueError, match="matching lengths"):
        store.add_texts(["alpha"], ids=[])
    with pytest.raises(ValueError, match="unsupported"):
        store.add_texts(["alpha"], unknown=True)
    with pytest.raises(ValueError, match="unsupported"):
        store.similarity_search("alpha", unknown=True)
    with pytest.raises(ValueError, match="explicit ids"):
        store.delete()
    with pytest.raises(ValueError, match="explicit FabricClient"):
        LangChainStore.from_texts(["alpha"], TestEmbeddings())


@pytest.mark.integration
def test_llama_roundtrip_filters_and_reference_delete(client: FabricClient) -> None:
    source = str(uuid4())
    reference = str(uuid4())
    nodes = [
        TextNode(
            id_=str(uuid4()),
            text=text,
            metadata={"source": source},
            embedding=vector,
            relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},
        )
        for text, vector in [
            ("alpha document", [1.0, 0.0, 0.0]),
            ("beta document", [0.0, 1.0, 0.0]),
        ]
    ]
    store = LlamaStore(client)
    assert store.client is client
    assert store.add(nodes) == [node.node_id for node in nodes]
    query = VectorStoreQuery(
        query_embedding=[1.0, 0.0, 0.0],
        similarity_top_k=2,
        filters=MetadataFilters(filters=[MetadataFilter(key="source", value=source)]),
    )
    result = store.query(query)
    assert result.ids == [node.node_id for node in nodes]
    assert result.nodes is not None
    assert result.nodes[0].get_content() == "alpha document"
    assert result.nodes[0].metadata == {"source": source}
    assert result.nodes[0].ref_doc_id == reference
    assert result.similarities == pytest.approx([1.0, 0.0])
    store.delete(reference)
    assert store.query(query).ids == []
    store.add(nodes[:1])
    store.delete_nodes(node_ids=[nodes[0].node_id])
    assert store.query(query).ids == []


def test_llama_rejects_unimplemented_search_options(client: FabricClient) -> None:
    store = LlamaStore(client)
    for query in [
        VectorStoreQuery(),
        VectorStoreQuery(query_embedding=[1.0, 0.0, 0.0], mode=VectorStoreQueryMode.HYBRID),
        VectorStoreQuery(query_embedding=[1.0, 0.0, 0.0], doc_ids=["one"]),
        VectorStoreQuery(
            query_embedding=[1.0, 0.0, 0.0],
            filters=MetadataFilters(
                filters=[MetadataFilter(key="kind", value="x")], condition=FilterCondition.OR
            ),
        ),
        VectorStoreQuery(
            query_embedding=[1.0, 0.0, 0.0],
            filters=MetadataFilters(filters=[MetadataFilter(key="kind", value=1)]),
        ),
        VectorStoreQuery(
            query_embedding=[1.0, 0.0, 0.0],
            filters=MetadataFilters(
                filters=[MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)]
            ),
        ),
    ]:
        with pytest.raises(ValueError):
            store.query(query)
    with pytest.raises(ValueError, match="unsupported add"):
        store.add([], unknown=True)
    with pytest.raises(ValueError, match="unsupported delete"):
        store.delete("one", unknown=True)
    with pytest.raises(ValueError, match="explicit node IDs"):
        store.delete_nodes()
