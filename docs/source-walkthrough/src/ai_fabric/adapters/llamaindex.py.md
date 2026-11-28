# `src/ai_fabric/adapters/llamaindex.py`

Generated; edit the source or generator, then regenerate.

Purpose: the pinned LlamaIndex vector-store contract.

SHA-256: `8f1b6776c10ee37e2e4d01b659f5ff61adba1e5555a5d4c84cfe557185370e9e` · 137 source lines.

[Source](../../../../../src/ai_fabric/adapters/llamaindex.py) · [Walkthrough index](../../../index.md)

### Line 1

```text
"""LlamaIndex public vector-store adapter without private upstream inheritance."""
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
from collections.abc import Sequence
```

Import `Sequence` from `collections.abc`. At module initialization.

### Line 6

```text
from typing import Any
```

Import `Any` from `typing`. At module initialization.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text
from llama_index.core.schema import BaseNode, NodeRelationship, RelatedNodeInfo, TextNode
```

Import `BaseNode, NodeRelationship, RelatedNodeInfo, TextNode` from `llama_index.core.schema`. At module initialization.

### Line 9

```text
from llama_index.core.vector_stores.types import (
```

Import `BasePydanticVectorStore, FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode, VectorStoreQueryResult` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 10

```text
    BasePydanticVectorStore,
```

Import `BasePydanticVectorStore, FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode, VectorStoreQueryResult` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 11

```text
    FilterCondition,
```

Import `BasePydanticVectorStore, FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode, VectorStoreQueryResult` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 12

```text
    FilterOperator,
```

Import `BasePydanticVectorStore, FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode, VectorStoreQueryResult` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 13

```text
    MetadataFilter,
```

Import `BasePydanticVectorStore, FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode, VectorStoreQueryResult` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 14

```text
    MetadataFilters,
```

Import `BasePydanticVectorStore, FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode, VectorStoreQueryResult` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 15

```text
    VectorStoreQuery,
```

Import `BasePydanticVectorStore, FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode, VectorStoreQueryResult` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 16

```text
    VectorStoreQueryMode,
```

Import `BasePydanticVectorStore, FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode, VectorStoreQueryResult` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 17

```text
    VectorStoreQueryResult,
```

Import `BasePydanticVectorStore, FilterCondition, FilterOperator, MetadataFilter, MetadataFilters, VectorStoreQuery, VectorStoreQueryMode, VectorStoreQueryResult` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 18

```text
)
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 19

```text
from pydantic import PrivateAttr
```

Import `PrivateAttr` from `pydantic`. At module initialization.

### Line 20

```text

```

Separate logical steps without changing execution.

### Line 21

```text
from ai_fabric.client import FabricClient
```

Import `FabricClient` from `ai_fabric.client`. At module initialization.

### Line 22

```text
from ai_fabric.types import Document
```

Import `Document` from `ai_fabric.types`. At module initialization.

### Line 23

```text

```

Separate logical steps without changing execution.

### Line 24

```text

```

Separate logical steps without changing execution.

### Line 25

```text
class FabricVectorStore(BasePydanticVectorStore):
```

Define `FabricVectorStore` with base contract `BasePydanticVectorStore`.

### Line 26

```text
    stores_text: bool = True
```

Declare `stores_text` as `bool` with `True`. Within `FabricVectorStore`.

### Line 27

```text
    is_embedding_query: bool = True
```

Declare `is_embedding_query` as `bool` with `True`. Within `FabricVectorStore`.

### Line 28

```text
    _client: FabricClient = PrivateAttr()
```

Declare `_client` as `FabricClient` with `PrivateAttr()`. Within `FabricVectorStore`.

### Line 29

```text

```

Separate logical steps without changing execution.

### Line 30

```text
    def __init__(self, client: FabricClient, **kwargs: Any) -> None:
```

Define `__init__(self, client: FabricClient, **kwargs: Any)` with return type `None`.

### Line 31

```text
        super().__init__(**kwargs)
```

Evaluate `super().__init__(**kwargs)` for its documented operation or side effect. Within `__init__`.

### Line 32

```text
        self._client = client
```

Set `self._client` from `client`. Within `__init__`.

### Line 33

```text

```

Separate logical steps without changing execution.

### Line 34

```text
    @property
```

Apply a decorator to register or transform the following definition: `property`.

### Line 35

```text
    def client(self) -> FabricClient:
```

Define `client(self)` with return type `FabricClient`.

### Line 36

```text
        return self._client
```

Return `self._client` to the caller. Within `client`.

### Line 37

```text

```

Separate logical steps without changing execution.

### Line 38

```text
    def add(self, nodes: Sequence[BaseNode], **add_kwargs: Any) -> list[str]:
```

Define `add(self, nodes: Sequence&#91;BaseNode&#93;, **add_kwargs: Any)` with return type `list&#91;str&#93;`.

### Line 39

```text
        if add_kwargs:
```

Select the branch using `add_kwargs`. Within `add`.

### Line 40

```text
            raise ValueError("unsupported add arguments")
```

Stop this path with `ValueError("unsupported add arguments")`; preserve the failure rather than reporting success. Within `add`.

### Line 41

```text
        documents = [
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=node.node_id,                 text=node.get_content(),                 embedding=node.get_embedding(),                 model_version=self._client.config.model_version,                 metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},             )             for node in nodes         &#93;`. Within `add`.

### Line 42

```text
            Document(
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=node.node_id,                 text=node.get_content(),                 embedding=node.get_embedding(),                 model_version=self._client.config.model_version,                 metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},             )             for node in nodes         &#93;`. Within `add`.

### Line 43

```text
                tenant_id=self._client.config.tenant_id,
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=node.node_id,                 text=node.get_content(),                 embedding=node.get_embedding(),                 model_version=self._client.config.model_version,                 metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},             )             for node in nodes         &#93;`. Within `add`.

### Line 44

```text
                document_id=node.node_id,
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=node.node_id,                 text=node.get_content(),                 embedding=node.get_embedding(),                 model_version=self._client.config.model_version,                 metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},             )             for node in nodes         &#93;`. Within `add`.

### Line 45

```text
                text=node.get_content(),
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=node.node_id,                 text=node.get_content(),                 embedding=node.get_embedding(),                 model_version=self._client.config.model_version,                 metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},             )             for node in nodes         &#93;`. Within `add`.

### Line 46

```text
                embedding=node.get_embedding(),
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=node.node_id,                 text=node.get_content(),                 embedding=node.get_embedding(),                 model_version=self._client.config.model_version,                 metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},             )             for node in nodes         &#93;`. Within `add`.

### Line 47

```text
                model_version=self._client.config.model_version,
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=node.node_id,                 text=node.get_content(),                 embedding=node.get_embedding(),                 model_version=self._client.config.model_version,                 metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},             )             for node in nodes         &#93;`. Within `add`.

### Line 48

```text
                metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=node.node_id,                 text=node.get_content(),                 embedding=node.get_embedding(),                 model_version=self._client.config.model_version,                 metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},             )             for node in nodes         &#93;`. Within `add`.

### Line 49

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `add`.

### Line 50

```text
            for node in nodes
```

Set `documents` from `&#91;             Document(                 tenant_id=self._client.config.tenant_id,                 document_id=node.node_id,                 text=node.get_content(),                 embedding=node.get_embedding(),                 model_version=self._client.config.model_version,                 metadata={**node.metadata, "__ref_doc_id": node.ref_doc_id or node.node_id},             )             for node in nodes         &#93;`. Within `add`.

### Line 51

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `add`.

### Line 52

```text
        self._client.insert_documents(documents)
```

Evaluate `self._client.insert_documents(documents)` for its documented operation or side effect. Within `add`.

### Line 53

```text
        return [node.node_id for node in nodes]
```

Return `&#91;node.node_id for node in nodes&#93;` to the caller. Within `add`.

### Line 54

```text

```

Separate logical steps without changing execution.

### Line 55

```text
    def delete(self, ref_doc_id: str, **delete_kwargs: Any) -> None:
```

Define `delete(self, ref_doc_id: str, **delete_kwargs: Any)` with return type `None`.

### Line 56

```text
        if delete_kwargs:
```

Select the branch using `delete_kwargs`. Within `delete`.

### Line 57

```text
            raise ValueError("unsupported delete arguments")
```

Stop this path with `ValueError("unsupported delete arguments")`; preserve the failure rather than reporting success. Within `delete`.

### Line 58

```text
        rows = self._client.query(
```

Set `rows` from `self._client.query(             "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "             "AND model_version = {model:String} AND metadata&#91;{key:String}&#93; = {ref:String}",             {                 "tenant": self._client.config.tenant_id,                 "model": self._client.config.model_version,                 "key": "__ref_doc_id",                 "ref": ref_doc_id,             },         ).rows`. Within `delete`.

### Line 59

```text
            "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "
```

Set `rows` from `self._client.query(             "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "             "AND model_version = {model:String} AND metadata&#91;{key:String}&#93; = {ref:String}",             {                 "tenant": self._client.config.tenant_id,                 "model": self._client.config.model_version,                 "key": "__ref_doc_id",                 "ref": ref_doc_id,             },         ).rows`. Within `delete`.

### Line 60

```text
            "AND model_version = {model:String} AND metadata[{key:String}] = {ref:String}",
```

Set `rows` from `self._client.query(             "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "             "AND model_version = {model:String} AND metadata&#91;{key:String}&#93; = {ref:String}",             {                 "tenant": self._client.config.tenant_id,                 "model": self._client.config.model_version,                 "key": "__ref_doc_id",                 "ref": ref_doc_id,             },         ).rows`. Within `delete`.

### Line 61

```text
            {
```

Set `rows` from `self._client.query(             "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "             "AND model_version = {model:String} AND metadata&#91;{key:String}&#93; = {ref:String}",             {                 "tenant": self._client.config.tenant_id,                 "model": self._client.config.model_version,                 "key": "__ref_doc_id",                 "ref": ref_doc_id,             },         ).rows`. Within `delete`.

### Line 62

```text
                "tenant": self._client.config.tenant_id,
```

Set `rows` from `self._client.query(             "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "             "AND model_version = {model:String} AND metadata&#91;{key:String}&#93; = {ref:String}",             {                 "tenant": self._client.config.tenant_id,                 "model": self._client.config.model_version,                 "key": "__ref_doc_id",                 "ref": ref_doc_id,             },         ).rows`. Within `delete`.

### Line 63

```text
                "model": self._client.config.model_version,
```

Set `rows` from `self._client.query(             "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "             "AND model_version = {model:String} AND metadata&#91;{key:String}&#93; = {ref:String}",             {                 "tenant": self._client.config.tenant_id,                 "model": self._client.config.model_version,                 "key": "__ref_doc_id",                 "ref": ref_doc_id,             },         ).rows`. Within `delete`.

### Line 64

```text
                "key": "__ref_doc_id",
```

Set `rows` from `self._client.query(             "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "             "AND model_version = {model:String} AND metadata&#91;{key:String}&#93; = {ref:String}",             {                 "tenant": self._client.config.tenant_id,                 "model": self._client.config.model_version,                 "key": "__ref_doc_id",                 "ref": ref_doc_id,             },         ).rows`. Within `delete`.

### Line 65

```text
                "ref": ref_doc_id,
```

Set `rows` from `self._client.query(             "SELECT document_id FROM documents FINAL WHERE tenant_id = {tenant:String} "             "AND model_version = {model:String} AND metadata&#91;{key:String}&#93; = {ref:String}",             {                 "tenant": self._client.config.tenant_id,                 "model": self._client.config.model_version,                 "key": "__ref_doc_id",                 "ref": ref_doc_id,             },         ).rows`. Within `delete`.

### Line 66

```text
            },
```

Close the multi-line expression for the surrounding statement. Within `delete`.

### Line 67

```text
        ).rows
```

Close the multi-line expression for the surrounding statement. Within `delete`.

### Line 68

```text
        self._client.delete_documents([str(row[0]) for row in rows])
```

Evaluate `self._client.delete_documents(&#91;str(row&#91;0&#93;) for row in rows&#93;)` for its documented operation or side effect. Within `delete`.

### Line 69

```text

```

Separate logical steps without changing execution.

### Line 70

```text
    def delete_nodes(
```

Define `delete_nodes(self, node_ids: list&#91;str&#93; | None=None, filters: MetadataFilters | None=None, **delete_kwargs: Any)` with return type `None`.

### Line 71

```text
        self,
```

Define `delete_nodes(self, node_ids: list&#91;str&#93; | None=None, filters: MetadataFilters | None=None, **delete_kwargs: Any)` with return type `None`.

### Line 72

```text
        node_ids: list[str] | None = None,
```

Define `delete_nodes(self, node_ids: list&#91;str&#93; | None=None, filters: MetadataFilters | None=None, **delete_kwargs: Any)` with return type `None`.

### Line 73

```text
        filters: MetadataFilters | None = None,
```

Define `delete_nodes(self, node_ids: list&#91;str&#93; | None=None, filters: MetadataFilters | None=None, **delete_kwargs: Any)` with return type `None`.

### Line 74

```text
        **delete_kwargs: Any,
```

Define `delete_nodes(self, node_ids: list&#91;str&#93; | None=None, filters: MetadataFilters | None=None, **delete_kwargs: Any)` with return type `None`.

### Line 75

```text
    ) -> None:
```

Close the multi-line expression for the surrounding statement. Within `delete_nodes`.

### Line 76

```text
        if node_ids is None or filters is not None or delete_kwargs:
```

Select the branch using `node_ids is None or filters is not None or delete_kwargs`. Within `delete_nodes`.

### Line 77

```text
            raise ValueError("delete_nodes requires explicit node IDs without filters")
```

Stop this path with `ValueError("delete_nodes requires explicit node IDs without filters")`; preserve the failure rather than reporting success. Within `delete_nodes`.

### Line 78

```text
        self._client.delete_documents(node_ids)
```

Evaluate `self._client.delete_documents(node_ids)` for its documented operation or side effect. Within `delete_nodes`.

### Line 79

```text

```

Separate logical steps without changing execution.

### Line 80

```text
    def query(self, query: VectorStoreQuery, **kwargs: Any) -> VectorStoreQueryResult:
```

Define `query(self, query: VectorStoreQuery, **kwargs: Any)` with return type `VectorStoreQueryResult`.

### Line 81

```text
        if kwargs or query.mode != VectorStoreQueryMode.DEFAULT:
```

Select the branch using `kwargs or query.mode != VectorStoreQueryMode.DEFAULT`. Within `query`.

### Line 82

```text
            raise ValueError("only default dense-vector search is supported")
```

Stop this path with `ValueError("only default dense-vector search is supported")`; preserve the failure rather than reporting success. Within `query`.

### Line 83

```text
        if (
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 84

```text
            query.doc_ids is not None
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 85

```text
            or query.node_ids is not None
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 86

```text
            or any(
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 87

```text
                value is not None
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 88

```text
                for value in (
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 89

```text
                    query.alpha,
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 90

```text
                    query.output_fields,
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 91

```text
                    query.embedding_field,
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 92

```text
                    query.mmr_threshold,
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 93

```text
                    query.sparse_top_k,
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 94

```text
                    query.hybrid_top_k,
```

Select the branch using `query.doc_ids is not None             or query.node_ids is not None             or any(                 value is not None                 for value in (                     query.alpha,                     query.output_fields,                     query.embedding_field,                     query.mmr_threshold,                     query.sparse_top_k,                     query.hybrid_top_k,                 )             )`. Within `query`.

### Line 95

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 96

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 97

```text
        ):
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 98

```text
            raise ValueError("document, node, and hybrid query controls are unsupported")
```

Stop this path with `ValueError("document, node, and hybrid query controls are unsupported")`; preserve the failure rather than reporting success. Within `query`.

### Line 99

```text
        if query.query_embedding is None:
```

Select the branch using `query.query_embedding is None`. Within `query`.

### Line 100

```text
            raise ValueError("query_embedding is required")
```

Stop this path with `ValueError("query_embedding is required")`; preserve the failure rather than reporting success. Within `query`.

### Line 101

```text
        metadata: dict[str, str] = {}
```

Declare `metadata` as `dict&#91;str, str&#93;` with `{}`. Within `query`.

### Line 102

```text
        if query.filters is not None:
```

Select the branch using `query.filters is not None`. Within `query`.

### Line 103

```text
            if query.filters.condition != FilterCondition.AND:
```

Select the branch using `query.filters.condition != FilterCondition.AND`. Within `query`.

### Line 104

```text
                raise ValueError("only AND metadata filters are supported")
```

Stop this path with `ValueError("only AND metadata filters are supported")`; preserve the failure rather than reporting success. Within `query`.

### Line 105

```text
            for item in query.filters.filters:
```

Process each `item` from `query.filters.filters`. Within `query`.

### Line 106

```text
                if not isinstance(item, MetadataFilter) or item.operator != FilterOperator.EQ:
```

Select the branch using `not isinstance(item, MetadataFilter) or item.operator != FilterOperator.EQ`. Within `query`.

### Line 107

```text
                    raise ValueError("only flat equality metadata filters are supported")
```

Stop this path with `ValueError("only flat equality metadata filters are supported")`; preserve the failure rather than reporting success. Within `query`.

### Line 108

```text
                if not isinstance(item.value, str):
```

Select the branch using `not isinstance(item.value, str)`. Within `query`.

### Line 109

```text
                    raise ValueError("metadata values must be strings")
```

Stop this path with `ValueError("metadata values must be strings")`; preserve the failure rather than reporting success. Within `query`.

### Line 110

```text
                if item.key in metadata:
```

Select the branch using `item.key in metadata`. Within `query`.

### Line 111

```text
                    raise ValueError("duplicate metadata filter keys are unsupported")
```

Stop this path with `ValueError("duplicate metadata filter keys are unsupported")`; preserve the failure rather than reporting success. Within `query`.

### Line 112

```text
                metadata[item.key] = item.value
```

Set `metadata&#91;item.key&#93;` from `item.value`. Within `query`.

### Line 113

```text
        hits = self._client.search_vectors(
```

Set `hits` from `self._client.search_vectors(             query.query_embedding, k=query.similarity_top_k, metadata=metadata or None         )`. Within `query`.

### Line 114

```text
            query.query_embedding, k=query.similarity_top_k, metadata=metadata or None
```

Set `hits` from `self._client.search_vectors(             query.query_embedding, k=query.similarity_top_k, metadata=metadata or None         )`. Within `query`.

### Line 115

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 116

```text
        return VectorStoreQueryResult(
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 117

```text
            nodes=[
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 118

```text
                TextNode(
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 119

```text
                    id_=hit.document.document_id,
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 120

```text
                    text=hit.document.text,
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 121

```text
                    embedding=hit.document.embedding,
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 122

```text
                    metadata={
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 123

```text
                        k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 124

```text
                    },
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 125

```text
                    relationships={
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 126

```text
                        NodeRelationship.SOURCE: RelatedNodeInfo(
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 127

```text
                            node_id=hit.document.metadata.get(
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 128

```text
                                "__ref_doc_id", hit.document.document_id
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 129

```text
                            )
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 130

```text
                        )
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 131

```text
                    },
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 132

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 133

```text
                for hit in hits
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 134

```text
            ],
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 135

```text
            similarities=[hit.score for hit in hits],
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 136

```text
            ids=[hit.document.document_id for hit in hits],
```

Return `VectorStoreQueryResult(             nodes=&#91;                 TextNode(                     id_=hit.document.document_id,                     text=hit.document.text,                     embedding=hit.document.embedding,                     metadata={                         k: v for k, v in hit.document.metadata.items() if k != "__ref_doc_id"                     },                     relationships={                         NodeRelationship.SOURCE: RelatedNodeInfo(                             node_id=hit.document.metadata.get(                                 "__ref_doc_id", hit.document.document_id                             )                         )                     },                 )                 for hit in hits             &#93;,             similarities=&#91;hit.score for hit in hits&#93;,             ids=&#91;hit.document.document_id for hit in hits&#93;,         )` to the caller. Within `query`.

### Line 137

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `query`.
