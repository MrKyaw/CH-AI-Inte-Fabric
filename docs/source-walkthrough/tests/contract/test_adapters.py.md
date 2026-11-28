# `tests/contract/test_adapters.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `7cb493fe7902d65ee0639d4d5b1b5dd0df14b94017b1291b360ce6257c5868c3` · 137 source lines.

[Source](../../../../tests/contract/test_adapters.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Exercise pinned framework public contracts against the real database fixture."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from uuid import uuid4
```

Import `uuid4` from `uuid`. At module initialization.

### Line 4

```text

```

Separate logical steps without changing execution.

### Line 5

```text
import pytest
```

Load dependencies: `pytest`. At module initialization.

### Line 6

```text
from langchain_core.embeddings import Embeddings
```

Import `Embeddings` from `langchain_core.embeddings`. At module initialization.

### Line 7

```text
from llama_index.core.schema import NodeRelationship, RelatedNodeInfo, TextNode
```

Import `NodeRelationship, RelatedNodeInfo, TextNode` from `llama_index.core.schema`. At module initialization.

### Line 8

```text
from llama_index.core.vector_stores.types import (
```

Import `FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 9

```text
    FilterCondition,
```

Import `FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 10

```text
    FilterOperator,
```

Import `FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 11

```text
    MetadataFilter,
```

Import `FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 12

```text
    MetadataFilters,
```

Import `FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 13

```text
    VectorStoreQuery,
```

Import `FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 14

```text
    VectorStoreQueryMode,
```

Import `FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 15

```text
)
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 16

```text

```

Separate logical steps without changing execution.

### Line 17

```text
from ai_fabric import FabricClient
```

Import `FabricClient` from `ai_fabric`. At module initialization.

### Line 18

```text
from ai_fabric.adapters.langchain import FabricVectorStore as LangChainStore
```

Import `FabricVectorStore` from `ai_fabric.adapters.langchain`. At module initialization.

### Line 19

```text
from ai_fabric.adapters.llamaindex import FabricVectorStore as LlamaStore
```

Import `FabricVectorStore` from `ai_fabric.adapters.llamaindex`. At module initialization.

### Line 20

```text

```

Separate logical steps without changing execution.

### Line 21

```text

```

Separate logical steps without changing execution.

### Line 22

```text
class TestEmbeddings(Embeddings):
```

Define `TestEmbeddings` with base contract `Embeddings`.

### Line 23

```text
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
```

Define `embed_documents(self, texts: list&#91;str&#93;)` with return type `list&#91;list&#91;float&#93;&#93;`.

### Line 24

```text
        return [self.embed_query(text) for text in texts]
```

Return `&#91;self.embed_query(text) for text in texts&#93;` to the caller. Within `embed_documents`.

### Line 25

```text

```

Separate logical steps without changing execution.

### Line 26

```text
    def embed_query(self, text: str) -> list[float]:
```

Define `embed_query(self, text: str)` with return type `list&#91;float&#93;`.

### Line 27

```text
        return [1.0, 0.0, 0.0] if "alpha" in text else [0.0, 1.0, 0.0]
```

Return `&#91;1.0, 0.0, 0.0&#93; if "alpha" in text else &#91;0.0, 1.0, 0.0&#93;` to the caller. Within `embed_query`.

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
@pytest.mark.integration
```

Complete Python expression syntax used by the surrounding operation.

### Line 31

```text
def test_langchain_roundtrip_retriever_and_delete(client: FabricClient) -> None:
```

Define `test_langchain_roundtrip_retriever_and_delete(client: FabricClient)` with return type `None`.

### Line 32

```text
    source = str(uuid4())
```

Set `source` from `str(uuid4())`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 33

```text
    identifiers = [str(uuid4()), str(uuid4())]
```

Set `identifiers` from `&#91;str(uuid4()), str(uuid4())&#93;`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 34

```text
    store = LangChainStore.from_texts(
```

Set `store` from `LangChainStore.from_texts(         &#91;"alpha document", "beta document"&#93;,         TestEmbeddings(),         metadatas=&#91;{"source": source}, {"source": source}&#93;,         client=client,         ids=identifiers,     )`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 35

```text
        ["alpha document", "beta document"],
```

Set `store` from `LangChainStore.from_texts(         &#91;"alpha document", "beta document"&#93;,         TestEmbeddings(),         metadatas=&#91;{"source": source}, {"source": source}&#93;,         client=client,         ids=identifiers,     )`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 36

```text
        TestEmbeddings(),
```

Set `store` from `LangChainStore.from_texts(         &#91;"alpha document", "beta document"&#93;,         TestEmbeddings(),         metadatas=&#91;{"source": source}, {"source": source}&#93;,         client=client,         ids=identifiers,     )`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 37

```text
        metadatas=[{"source": source}, {"source": source}],
```

Set `store` from `LangChainStore.from_texts(         &#91;"alpha document", "beta document"&#93;,         TestEmbeddings(),         metadatas=&#91;{"source": source}, {"source": source}&#93;,         client=client,         ids=identifiers,     )`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 38

```text
        client=client,
```

Set `store` from `LangChainStore.from_texts(         &#91;"alpha document", "beta document"&#93;,         TestEmbeddings(),         metadatas=&#91;{"source": source}, {"source": source}&#93;,         client=client,         ids=identifiers,     )`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 39

```text
        ids=identifiers,
```

Set `store` from `LangChainStore.from_texts(         &#91;"alpha document", "beta document"&#93;,         TestEmbeddings(),         metadatas=&#91;{"source": source}, {"source": source}&#93;,         client=client,         ids=identifiers,     )`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 40

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 41

```text
    assert store.embeddings is not None
```

Require `store.embeddings is not None`; a false result fails this assertion. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 42

```text
    docs = store.as_retriever(search_kwargs={"k": 1, "filter": {"source": source}}).invoke("alpha")
```

Set `docs` from `store.as_retriever(search_kwargs={"k": 1, "filter": {"source": source}}).invoke("alpha")`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 43

```text
    assert docs[0].id == identifiers[0]
```

Require `docs&#91;0&#93;.id == identifiers&#91;0&#93;`; a false result fails this assertion. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 44

```text
    assert docs[0].page_content == "alpha document"
```

Require `docs&#91;0&#93;.page_content == "alpha document"`; a false result fails this assertion. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 45

```text
    assert docs[0].metadata == {"source": source}
```

Require `docs&#91;0&#93;.metadata == {"source": source}`; a false result fails this assertion. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 46

```text
    scored = store.similarity_search_with_score("alpha", k=2, filter={"source": source})
```

Set `scored` from `store.similarity_search_with_score("alpha", k=2, filter={"source": source})`. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 47

```text
    assert scored[0][1] == pytest.approx(1.0)
```

Require `scored&#91;0&#93;&#91;1&#93; == pytest.approx(1.0)`; a false result fails this assertion. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 48

```text
    assert scored[1][1] == pytest.approx(0.0)
```

Require `scored&#91;1&#93;&#91;1&#93; == pytest.approx(0.0)`; a false result fails this assertion. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 49

```text
    assert store.delete(ids=identifiers)
```

Require `store.delete(ids=identifiers)`; a false result fails this assertion. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 50

```text
    assert store.similarity_search("alpha", filter={"source": source}) == []
```

Require `store.similarity_search("alpha", filter={"source": source}) == &#91;&#93;`; a false result fails this assertion. Within `test_langchain_roundtrip_retriever_and_delete`.

### Line 51

```text

```

Separate logical steps without changing execution.

### Line 52

```text

```

Separate logical steps without changing execution.

### Line 53

```text
def test_langchain_rejects_unsupported_controls(client: FabricClient) -> None:
```

Define `test_langchain_rejects_unsupported_controls(client: FabricClient)` with return type `None`.

### Line 54

```text
    store = LangChainStore(client, TestEmbeddings())
```

Set `store` from `LangChainStore(client, TestEmbeddings())`. Within `test_langchain_rejects_unsupported_controls`.

### Line 55

```text
    assert store.add_texts([]) == []
```

Require `store.add_texts(&#91;&#93;) == &#91;&#93;`; a false result fails this assertion. Within `test_langchain_rejects_unsupported_controls`.

### Line 56

```text
    with pytest.raises(ValueError, match="matching lengths"):
```

Enter resource context `pytest.raises(ValueError, match="matching lengths")` and run its cleanup on exit. Within `test_langchain_rejects_unsupported_controls`.

### Line 57

```text
        store.add_texts(["alpha"], ids=[])
```

Evaluate `store.add_texts(&#91;"alpha"&#93;, ids=&#91;&#93;)` for its documented operation or side effect. Within `test_langchain_rejects_unsupported_controls`.

### Line 58

```text
    with pytest.raises(ValueError, match="unsupported"):
```

Enter resource context `pytest.raises(ValueError, match="unsupported")` and run its cleanup on exit. Within `test_langchain_rejects_unsupported_controls`.

### Line 59

```text
        store.add_texts(["alpha"], unknown=True)
```

Evaluate `store.add_texts(&#91;"alpha"&#93;, unknown=True)` for its documented operation or side effect. Within `test_langchain_rejects_unsupported_controls`.

### Line 60

```text
    with pytest.raises(ValueError, match="unsupported"):
```

Enter resource context `pytest.raises(ValueError, match="unsupported")` and run its cleanup on exit. Within `test_langchain_rejects_unsupported_controls`.

### Line 61

```text
        store.similarity_search("alpha", unknown=True)
```

Evaluate `store.similarity_search("alpha", unknown=True)` for its documented operation or side effect. Within `test_langchain_rejects_unsupported_controls`.

### Line 62

```text
    with pytest.raises(ValueError, match="explicit ids"):
```

Enter resource context `pytest.raises(ValueError, match="explicit ids")` and run its cleanup on exit. Within `test_langchain_rejects_unsupported_controls`.

### Line 63

```text
        store.delete()
```

Evaluate `store.delete()` for its documented operation or side effect. Within `test_langchain_rejects_unsupported_controls`.

### Line 64

```text
    with pytest.raises(ValueError, match="explicit FabricClient"):
```

Enter resource context `pytest.raises(ValueError, match="explicit FabricClient")` and run its cleanup on exit. Within `test_langchain_rejects_unsupported_controls`.

### Line 65

```text
        LangChainStore.from_texts(["alpha"], TestEmbeddings())
```

Evaluate `LangChainStore.from_texts(&#91;"alpha"&#93;, TestEmbeddings())` for its documented operation or side effect. Within `test_langchain_rejects_unsupported_controls`.

### Line 66

```text

```

Separate logical steps without changing execution.

### Line 67

```text

```

Separate logical steps without changing execution.

### Line 68

```text
@pytest.mark.integration
```

Complete Python expression syntax used by the surrounding operation.

### Line 69

```text
def test_llama_roundtrip_filters_and_reference_delete(client: FabricClient) -> None:
```

Define `test_llama_roundtrip_filters_and_reference_delete(client: FabricClient)` with return type `None`.

### Line 70

```text
    source = str(uuid4())
```

Set `source` from `str(uuid4())`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 71

```text
    reference = str(uuid4())
```

Set `reference` from `str(uuid4())`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 72

```text
    nodes = [
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 73

```text
        TextNode(
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 74

```text
            id_=str(uuid4()),
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 75

```text
            text=text,
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 76

```text
            metadata={"source": source},
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 77

```text
            embedding=vector,
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 78

```text
            relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 79

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 80

```text
        for text, vector in [
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 81

```text
            ("alpha document", [1.0, 0.0, 0.0]),
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 82

```text
            ("beta document", [0.0, 1.0, 0.0]),
```

Set `nodes` from `&#91;         TextNode(             id_=str(uuid4()),             text=text,             metadata={"source": source},             embedding=vector,             relationships={NodeRelationship.SOURCE: RelatedNodeInfo(node_id=reference)},         )         for text, vector in &#91;             ("alpha document", &#91;1.0, 0.0, 0.0&#93;),             ("beta document", &#91;0.0, 1.0, 0.0&#93;),         &#93;     &#93;`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 83

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 84

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 85

```text
    store = LlamaStore(client)
```

Set `store` from `LlamaStore(client)`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 86

```text
    assert store.client is client
```

Require `store.client is client`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 87

```text
    assert store.add(nodes) == [node.node_id for node in nodes]
```

Require `store.add(nodes) == &#91;node.node_id for node in nodes&#93;`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 88

```text
    query = VectorStoreQuery(
```

Set `query` from `VectorStoreQuery(         query_embedding=&#91;1.0, 0.0, 0.0&#93;,         similarity_top_k=2,         filters=MetadataFilters(filters=&#91;MetadataFilter(key="source", value=source)&#93;),     )`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 89

```text
        query_embedding=[1.0, 0.0, 0.0],
```

Set `query` from `VectorStoreQuery(         query_embedding=&#91;1.0, 0.0, 0.0&#93;,         similarity_top_k=2,         filters=MetadataFilters(filters=&#91;MetadataFilter(key="source", value=source)&#93;),     )`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 90

```text
        similarity_top_k=2,
```

Set `query` from `VectorStoreQuery(         query_embedding=&#91;1.0, 0.0, 0.0&#93;,         similarity_top_k=2,         filters=MetadataFilters(filters=&#91;MetadataFilter(key="source", value=source)&#93;),     )`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 91

```text
        filters=MetadataFilters(filters=[MetadataFilter(key="source", value=source)]),
```

Set `query` from `VectorStoreQuery(         query_embedding=&#91;1.0, 0.0, 0.0&#93;,         similarity_top_k=2,         filters=MetadataFilters(filters=&#91;MetadataFilter(key="source", value=source)&#93;),     )`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 92

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 93

```text
    result = store.query(query)
```

Set `result` from `store.query(query)`. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 94

```text
    assert result.ids == [node.node_id for node in nodes]
```

Require `result.ids == &#91;node.node_id for node in nodes&#93;`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 95

```text
    assert result.nodes is not None
```

Require `result.nodes is not None`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 96

```text
    assert result.nodes[0].get_content() == "alpha document"
```

Require `result.nodes&#91;0&#93;.get_content() == "alpha document"`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 97

```text
    assert result.nodes[0].metadata == {"source": source}
```

Require `result.nodes&#91;0&#93;.metadata == {"source": source}`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 98

```text
    assert result.nodes[0].ref_doc_id == reference
```

Require `result.nodes&#91;0&#93;.ref_doc_id == reference`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 99

```text
    assert result.similarities == pytest.approx([1.0, 0.0])
```

Require `result.similarities == pytest.approx(&#91;1.0, 0.0&#93;)`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 100

```text
    store.delete(reference)
```

Evaluate `store.delete(reference)` for its documented operation or side effect. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 101

```text
    assert store.query(query).ids == []
```

Require `store.query(query).ids == &#91;&#93;`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 102

```text
    store.add(nodes[:1])
```

Evaluate `store.add(nodes&#91;:1&#93;)` for its documented operation or side effect. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 103

```text
    store.delete_nodes(node_ids=[nodes[0].node_id])
```

Evaluate `store.delete_nodes(node_ids=&#91;nodes&#91;0&#93;.node_id&#93;)` for its documented operation or side effect. Within `test_llama_roundtrip_filters_and_reference_delete`.

### Line 104

```text
    assert store.query(query).ids == []
```

Require `store.query(query).ids == &#91;&#93;`; a false result fails this assertion. Within `test_llama_roundtrip_filters_and_reference_delete`.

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
def test_llama_rejects_unimplemented_search_options(client: FabricClient) -> None:
```

Define `test_llama_rejects_unimplemented_search_options(client: FabricClient)` with return type `None`.

### Line 108

```text
    store = LlamaStore(client)
```

Set `store` from `LlamaStore(client)`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 109

```text
    for query in [
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 110

```text
        VectorStoreQuery(),
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 111

```text
        VectorStoreQuery(query_embedding=[1.0, 0.0, 0.0], mode=VectorStoreQueryMode.HYBRID),
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 112

```text
        VectorStoreQuery(query_embedding=[1.0, 0.0, 0.0], doc_ids=["one"]),
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 113

```text
        VectorStoreQuery(
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 114

```text
            query_embedding=[1.0, 0.0, 0.0],
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 115

```text
            filters=MetadataFilters(
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 116

```text
                filters=[MetadataFilter(key="kind", value="x")], condition=FilterCondition.OR
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 117

```text
            ),
```

Close the multi-line expression for the surrounding statement. Within `test_llama_rejects_unimplemented_search_options`.

### Line 118

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_llama_rejects_unimplemented_search_options`.

### Line 119

```text
        VectorStoreQuery(
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 120

```text
            query_embedding=[1.0, 0.0, 0.0],
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 121

```text
            filters=MetadataFilters(filters=[MetadataFilter(key="kind", value=1)]),
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 122

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_llama_rejects_unimplemented_search_options`.

### Line 123

```text
        VectorStoreQuery(
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 124

```text
            query_embedding=[1.0, 0.0, 0.0],
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 125

```text
            filters=MetadataFilters(
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 126

```text
                filters=[MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)]
```

Process each `query` from `&#91;         VectorStoreQuery(),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, mode=VectorStoreQueryMode.HYBRID),         VectorStoreQuery(query_embedding=&#91;1.0, 0.0, 0.0&#93;, doc_ids=&#91;"one"&#93;),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x")&#93;, condition=FilterCondition.OR             ),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(filters=&#91;MetadataFilter(key="kind", value=1)&#93;),         ),         VectorStoreQuery(             query_embedding=&#91;1.0, 0.0, 0.0&#93;,             filters=MetadataFilters(                 filters=&#91;MetadataFilter(key="kind", value="x", operator=FilterOperator.NE)&#93;             ),         ),     &#93;`. Within `test_llama_rejects_unimplemented_search_options`.

### Line 127

```text
            ),
```

Close the multi-line expression for the surrounding statement. Within `test_llama_rejects_unimplemented_search_options`.

### Line 128

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_llama_rejects_unimplemented_search_options`.

### Line 129

```text
    ]:
```

Close the multi-line expression for the surrounding statement. Within `test_llama_rejects_unimplemented_search_options`.

### Line 130

```text
        with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_llama_rejects_unimplemented_search_options`.

### Line 131

```text
            store.query(query)
```

Evaluate `store.query(query)` for its documented operation or side effect. Within `test_llama_rejects_unimplemented_search_options`.

### Line 132

```text
    with pytest.raises(ValueError, match="unsupported add"):
```

Enter resource context `pytest.raises(ValueError, match="unsupported add")` and run its cleanup on exit. Within `test_llama_rejects_unimplemented_search_options`.

### Line 133

```text
        store.add([], unknown=True)
```

Evaluate `store.add(&#91;&#93;, unknown=True)` for its documented operation or side effect. Within `test_llama_rejects_unimplemented_search_options`.

### Line 134

```text
    with pytest.raises(ValueError, match="unsupported delete"):
```

Enter resource context `pytest.raises(ValueError, match="unsupported delete")` and run its cleanup on exit. Within `test_llama_rejects_unimplemented_search_options`.

### Line 135

```text
        store.delete("one", unknown=True)
```

Evaluate `store.delete("one", unknown=True)` for its documented operation or side effect. Within `test_llama_rejects_unimplemented_search_options`.

### Line 136

```text
    with pytest.raises(ValueError, match="explicit node IDs"):
```

Enter resource context `pytest.raises(ValueError, match="explicit node IDs")` and run its cleanup on exit. Within `test_llama_rejects_unimplemented_search_options`.

### Line 137

```text
        store.delete_nodes()
```

Evaluate `store.delete_nodes()` for its documented operation or side effect. Within `test_llama_rejects_unimplemented_search_options`.
