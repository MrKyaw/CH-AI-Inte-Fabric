# `examples/evaluate_rag.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `236a713b5fa90c7cc72c1b81f5ac1a09f2d3ac7a2838762f643b078288f4312c` · 97 source lines.

[Source](../../../examples/evaluate_rag.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Reproducible local-model retrieval evaluation with raw source IDs and scores."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import json
```

Load dependencies: `json`. At module initialization.

### Line 4

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 5

```text

```

Separate logical steps without changing execution.

### Line 6

```text
from ai_fabric import FabricClient, FabricConfig
```

Import `FabricClient, FabricConfig` from `ai_fabric`. At module initialization.

### Line 7

```text
from ai_fabric.embeddings import DIMENSIONS, MODEL_VERSION, LocalEmbedder
```

Import `DIMENSIONS, MODEL_VERSION, LocalEmbedder` from `ai_fabric.embeddings`. At module initialization.

### Line 8

```text
from ai_fabric.rag import ExtractiveRag
```

Import `ExtractiveRag` from `ai_fabric.rag`. At module initialization.

### Line 9

```text
from ai_fabric.types import Document
```

Import `Document` from `ai_fabric.types`. At module initialization.

### Line 10

```text

```

Separate logical steps without changing execution.

### Line 11

```text
CORPUS = [
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 12

```text
    (
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 13

```text
        "features",
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 14

```text
        "Historical feature joins prevent future data leakage using event and "
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 15

```text
        "availability time cutoffs.",
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 16

```text
    ),
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 17

```text
    (
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 18

```text
        "streaming",
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 19

```text
        "Kafka transports messages through topics from producers to consumers. "
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 20

```text
        "Consumers acknowledge offsets after durable processing.",
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 21

```text
    ),
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 22

```text
    (
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 23

```text
        "retrieval",
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 24

```text
        "Semantic retrieval compares numerical document embeddings using cosine "
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 25

```text
        "similarity and returns source identifiers.",
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 26

```text
    ),
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 27

```text
    (
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 28

```text
        "tenants",
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 29

```text
        "Tenant authorization isolates each customer's documents and features. "
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 30

```text
        "Server-side policies prevent cross-tenant data access.",
```

Set `CORPUS` from `&#91;     (         "features",         "Historical feature joins prevent future data leakage using event and "         "availability time cutoffs.",     ),     (         "streaming",         "Kafka transports messages through topics from producers to consumers. "         "Consumers acknowledge offsets after durable processing.",     ),     (         "retrieval",         "Semantic retrieval compares numerical document embeddings using cosine "         "similarity and returns source identifiers.",     ),     (         "tenants",         "Tenant authorization isolates each customer's documents and features. "         "Server-side policies prevent cross-tenant data access.",     ), &#93;`. At module initialization.

### Line 31

```text
    ),
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 32

```text
]
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 33

```text
QUESTIONS = [
```

Set `QUESTIONS` from `&#91;     ("How do historical feature joins avoid future data leakage?", "features"),     ("How do Kafka producers deliver messages to consumers?", "streaming"),     ("How does semantic search rank embeddings?", "retrieval"),     ("How are different customers' documents kept isolated?", "tenants"), &#93;`. At module initialization.

### Line 34

```text
    ("How do historical feature joins avoid future data leakage?", "features"),
```

Set `QUESTIONS` from `&#91;     ("How do historical feature joins avoid future data leakage?", "features"),     ("How do Kafka producers deliver messages to consumers?", "streaming"),     ("How does semantic search rank embeddings?", "retrieval"),     ("How are different customers' documents kept isolated?", "tenants"), &#93;`. At module initialization.

### Line 35

```text
    ("How do Kafka producers deliver messages to consumers?", "streaming"),
```

Set `QUESTIONS` from `&#91;     ("How do historical feature joins avoid future data leakage?", "features"),     ("How do Kafka producers deliver messages to consumers?", "streaming"),     ("How does semantic search rank embeddings?", "retrieval"),     ("How are different customers' documents kept isolated?", "tenants"), &#93;`. At module initialization.

### Line 36

```text
    ("How does semantic search rank embeddings?", "retrieval"),
```

Set `QUESTIONS` from `&#91;     ("How do historical feature joins avoid future data leakage?", "features"),     ("How do Kafka producers deliver messages to consumers?", "streaming"),     ("How does semantic search rank embeddings?", "retrieval"),     ("How are different customers' documents kept isolated?", "tenants"), &#93;`. At module initialization.

### Line 37

```text
    ("How are different customers' documents kept isolated?", "tenants"),
```

Set `QUESTIONS` from `&#91;     ("How do historical feature joins avoid future data leakage?", "features"),     ("How do Kafka producers deliver messages to consumers?", "streaming"),     ("How does semantic search rank embeddings?", "retrieval"),     ("How are different customers' documents kept isolated?", "tenants"), &#93;`. At module initialization.

### Line 38

```text
]
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 39

```text

```

Separate logical steps without changing execution.

### Line 40

```text

```

Separate logical steps without changing execution.

### Line 41

```text
def main() -> None:
```

Define `main()` with return type `None`.

### Line 42

```text
    embedder = LocalEmbedder()
```

Set `embedder` from `LocalEmbedder()`. Within `main`.

### Line 43

```text
    vectors = embedder.embed([text for _, text in CORPUS])
```

Set `vectors` from `embedder.embed(&#91;text for _, text in CORPUS&#93;)`. Within `main`.

### Line 44

```text
    queries = embedder.embed([question for question, _ in QUESTIONS])
```

Set `queries` from `embedder.embed(&#91;question for question, _ in QUESTIONS&#93;)`. Within `main`.

### Line 45

```text
    config = FabricConfig.from_env().model_copy(
```

Set `config` from `FabricConfig.from_env().model_copy(         update={"dimensions": DIMENSIONS, "model_version": MODEL_VERSION}     )`. Within `main`.

### Line 46

```text
        update={"dimensions": DIMENSIONS, "model_version": MODEL_VERSION}
```

Set `config` from `FabricConfig.from_env().model_copy(         update={"dimensions": DIMENSIONS, "model_version": MODEL_VERSION}     )`. Within `main`.

### Line 47

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 48

```text
    records = []
```

Set `records` from `&#91;&#93;`. Within `main`.

### Line 49

```text
    with FabricClient(config) as client:
```

Enter resource context `FabricClient(config)` and run its cleanup on exit. Within `main`.

### Line 50

```text
        client.insert_documents(
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 51

```text
            [
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 52

```text
                Document(
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 53

```text
                    tenant_id=config.tenant_id,
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 54

```text
                    document_id=f"rag-eval-{doc_id}",
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 55

```text
                    text=text,
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 56

```text
                    embedding=vector,
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 57

```text
                    model_version=MODEL_VERSION,
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 58

```text
                    metadata={"evaluation": "rag-v1"},
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 59

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 60

```text
                for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"rag-eval-{doc_id}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"evaluation": "rag-v1"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 61

```text
            ]
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 62

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 63

```text
        for (question, expected), vector in zip(QUESTIONS, queries, strict=True):
```

Process each `(question, expected), vector` from `zip(QUESTIONS, queries, strict=True)`. Within `main`.

### Line 64

```text
            result = ExtractiveRag(client).answer(vector, k=3, metadata={"evaluation": "rag-v1"})
```

Set `result` from `ExtractiveRag(client).answer(vector, k=3, metadata={"evaluation": "rag-v1"})`. Within `main`.

### Line 65

```text
            sources = [hit.document.document_id for hit in result.sources]
```

Set `sources` from `&#91;hit.document.document_id for hit in result.sources&#93;`. Within `main`.

### Line 66

```text
            records.append(
```

Evaluate `records.append(                 {                     "question": question,                     "expected": f"rag-eval-{expected}",                     "retrieved": sources,                     "scores": &#91;hit.score for hit in result.sources&#93;,                     "hit_at_1": bool(sources and sources&#91;0&#93; == f"rag-eval-{expected}"),                     "hit_at_3": f"rag-eval-{expected}" in sources,                 }             )` for its documented operation or side effect. Within `main`.

### Line 67

```text
                {
```

Evaluate `records.append(                 {                     "question": question,                     "expected": f"rag-eval-{expected}",                     "retrieved": sources,                     "scores": &#91;hit.score for hit in result.sources&#93;,                     "hit_at_1": bool(sources and sources&#91;0&#93; == f"rag-eval-{expected}"),                     "hit_at_3": f"rag-eval-{expected}" in sources,                 }             )` for its documented operation or side effect. Within `main`.

### Line 68

```text
                    "question": question,
```

Evaluate `records.append(                 {                     "question": question,                     "expected": f"rag-eval-{expected}",                     "retrieved": sources,                     "scores": &#91;hit.score for hit in result.sources&#93;,                     "hit_at_1": bool(sources and sources&#91;0&#93; == f"rag-eval-{expected}"),                     "hit_at_3": f"rag-eval-{expected}" in sources,                 }             )` for its documented operation or side effect. Within `main`.

### Line 69

```text
                    "expected": f"rag-eval-{expected}",
```

Evaluate `records.append(                 {                     "question": question,                     "expected": f"rag-eval-{expected}",                     "retrieved": sources,                     "scores": &#91;hit.score for hit in result.sources&#93;,                     "hit_at_1": bool(sources and sources&#91;0&#93; == f"rag-eval-{expected}"),                     "hit_at_3": f"rag-eval-{expected}" in sources,                 }             )` for its documented operation or side effect. Within `main`.

### Line 70

```text
                    "retrieved": sources,
```

Evaluate `records.append(                 {                     "question": question,                     "expected": f"rag-eval-{expected}",                     "retrieved": sources,                     "scores": &#91;hit.score for hit in result.sources&#93;,                     "hit_at_1": bool(sources and sources&#91;0&#93; == f"rag-eval-{expected}"),                     "hit_at_3": f"rag-eval-{expected}" in sources,                 }             )` for its documented operation or side effect. Within `main`.

### Line 71

```text
                    "scores": [hit.score for hit in result.sources],
```

Evaluate `records.append(                 {                     "question": question,                     "expected": f"rag-eval-{expected}",                     "retrieved": sources,                     "scores": &#91;hit.score for hit in result.sources&#93;,                     "hit_at_1": bool(sources and sources&#91;0&#93; == f"rag-eval-{expected}"),                     "hit_at_3": f"rag-eval-{expected}" in sources,                 }             )` for its documented operation or side effect. Within `main`.

### Line 72

```text
                    "hit_at_1": bool(sources and sources[0] == f"rag-eval-{expected}"),
```

Evaluate `records.append(                 {                     "question": question,                     "expected": f"rag-eval-{expected}",                     "retrieved": sources,                     "scores": &#91;hit.score for hit in result.sources&#93;,                     "hit_at_1": bool(sources and sources&#91;0&#93; == f"rag-eval-{expected}"),                     "hit_at_3": f"rag-eval-{expected}" in sources,                 }             )` for its documented operation or side effect. Within `main`.

### Line 73

```text
                    "hit_at_3": f"rag-eval-{expected}" in sources,
```

Evaluate `records.append(                 {                     "question": question,                     "expected": f"rag-eval-{expected}",                     "retrieved": sources,                     "scores": &#91;hit.score for hit in result.sources&#93;,                     "hit_at_1": bool(sources and sources&#91;0&#93; == f"rag-eval-{expected}"),                     "hit_at_3": f"rag-eval-{expected}" in sources,                 }             )` for its documented operation or side effect. Within `main`.

### Line 74

```text
                }
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 75

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 76

```text
    report = {
```

Set `report` from `{         "dataset": "project-authored-rag-v1",         "model": MODEL_VERSION,         "dimensions": DIMENSIONS,         "corpus": CORPUS,         "queries": records,         "hit_at_1": sum(row&#91;"hit_at_1"&#93; for row in records) / len(records),         "hit_at_3": sum(row&#91;"hit_at_3"&#93; for row in records) / len(records),         "limitations": "Four synthetic questions; no general quality claim.",     }`. Within `main`.

### Line 77

```text
        "dataset": "project-authored-rag-v1",
```

Set `report` from `{         "dataset": "project-authored-rag-v1",         "model": MODEL_VERSION,         "dimensions": DIMENSIONS,         "corpus": CORPUS,         "queries": records,         "hit_at_1": sum(row&#91;"hit_at_1"&#93; for row in records) / len(records),         "hit_at_3": sum(row&#91;"hit_at_3"&#93; for row in records) / len(records),         "limitations": "Four synthetic questions; no general quality claim.",     }`. Within `main`.

### Line 78

```text
        "model": MODEL_VERSION,
```

Set `report` from `{         "dataset": "project-authored-rag-v1",         "model": MODEL_VERSION,         "dimensions": DIMENSIONS,         "corpus": CORPUS,         "queries": records,         "hit_at_1": sum(row&#91;"hit_at_1"&#93; for row in records) / len(records),         "hit_at_3": sum(row&#91;"hit_at_3"&#93; for row in records) / len(records),         "limitations": "Four synthetic questions; no general quality claim.",     }`. Within `main`.

### Line 79

```text
        "dimensions": DIMENSIONS,
```

Set `report` from `{         "dataset": "project-authored-rag-v1",         "model": MODEL_VERSION,         "dimensions": DIMENSIONS,         "corpus": CORPUS,         "queries": records,         "hit_at_1": sum(row&#91;"hit_at_1"&#93; for row in records) / len(records),         "hit_at_3": sum(row&#91;"hit_at_3"&#93; for row in records) / len(records),         "limitations": "Four synthetic questions; no general quality claim.",     }`. Within `main`.

### Line 80

```text
        "corpus": CORPUS,
```

Set `report` from `{         "dataset": "project-authored-rag-v1",         "model": MODEL_VERSION,         "dimensions": DIMENSIONS,         "corpus": CORPUS,         "queries": records,         "hit_at_1": sum(row&#91;"hit_at_1"&#93; for row in records) / len(records),         "hit_at_3": sum(row&#91;"hit_at_3"&#93; for row in records) / len(records),         "limitations": "Four synthetic questions; no general quality claim.",     }`. Within `main`.

### Line 81

```text
        "queries": records,
```

Set `report` from `{         "dataset": "project-authored-rag-v1",         "model": MODEL_VERSION,         "dimensions": DIMENSIONS,         "corpus": CORPUS,         "queries": records,         "hit_at_1": sum(row&#91;"hit_at_1"&#93; for row in records) / len(records),         "hit_at_3": sum(row&#91;"hit_at_3"&#93; for row in records) / len(records),         "limitations": "Four synthetic questions; no general quality claim.",     }`. Within `main`.

### Line 82

```text
        "hit_at_1": sum(row["hit_at_1"] for row in records) / len(records),
```

Set `report` from `{         "dataset": "project-authored-rag-v1",         "model": MODEL_VERSION,         "dimensions": DIMENSIONS,         "corpus": CORPUS,         "queries": records,         "hit_at_1": sum(row&#91;"hit_at_1"&#93; for row in records) / len(records),         "hit_at_3": sum(row&#91;"hit_at_3"&#93; for row in records) / len(records),         "limitations": "Four synthetic questions; no general quality claim.",     }`. Within `main`.

### Line 83

```text
        "hit_at_3": sum(row["hit_at_3"] for row in records) / len(records),
```

Set `report` from `{         "dataset": "project-authored-rag-v1",         "model": MODEL_VERSION,         "dimensions": DIMENSIONS,         "corpus": CORPUS,         "queries": records,         "hit_at_1": sum(row&#91;"hit_at_1"&#93; for row in records) / len(records),         "hit_at_3": sum(row&#91;"hit_at_3"&#93; for row in records) / len(records),         "limitations": "Four synthetic questions; no general quality claim.",     }`. Within `main`.

### Line 84

```text
        "limitations": "Four synthetic questions; no general quality claim.",
```

Set `report` from `{         "dataset": "project-authored-rag-v1",         "model": MODEL_VERSION,         "dimensions": DIMENSIONS,         "corpus": CORPUS,         "queries": records,         "hit_at_1": sum(row&#91;"hit_at_1"&#93; for row in records) / len(records),         "hit_at_3": sum(row&#91;"hit_at_3"&#93; for row in records) / len(records),         "limitations": "Four synthetic questions; no general quality claim.",     }`. Within `main`.

### Line 85

```text
    }
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 86

```text
    output = Path(".runtime/rag-evaluation.json")
```

Set `output` from `Path(".runtime/rag-evaluation.json")`. Within `main`.

### Line 87

```text
    output.parent.mkdir(parents=True, exist_ok=True)
```

Evaluate `output.parent.mkdir(parents=True, exist_ok=True)` for its documented operation or side effect. Within `main`.

### Line 88

```text
    output.write_text(json.dumps(report, indent=2) + "\n")
```

Evaluate `output.write_text(json.dumps(report, indent=2) + "\n")` for its documented operation or side effect. Within `main`.

### Line 89

```text
    print(
```

Evaluate `print(         json.dumps(             {"output": str(output), "hit_at_1": report&#91;"hit_at_1"&#93;, "hit_at_3": report&#91;"hit_at_3"&#93;}         )     )` for its documented operation or side effect. Within `main`.

### Line 90

```text
        json.dumps(
```

Evaluate `print(         json.dumps(             {"output": str(output), "hit_at_1": report&#91;"hit_at_1"&#93;, "hit_at_3": report&#91;"hit_at_3"&#93;}         )     )` for its documented operation or side effect. Within `main`.

### Line 91

```text
            {"output": str(output), "hit_at_1": report["hit_at_1"], "hit_at_3": report["hit_at_3"]}
```

Evaluate `print(         json.dumps(             {"output": str(output), "hit_at_1": report&#91;"hit_at_1"&#93;, "hit_at_3": report&#91;"hit_at_3"&#93;}         )     )` for its documented operation or side effect. Within `main`.

### Line 92

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 93

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 94

```text

```

Separate logical steps without changing execution.

### Line 95

```text

```

Separate logical steps without changing execution.

### Line 96

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 97

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. At module initialization.
