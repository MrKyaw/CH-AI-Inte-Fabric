# `examples/rag.py`

Generated; edit the source or generator, then regenerate.

Purpose: retrieval evidence and answer citations.

SHA-256: `17293ac70cb9707da9822789af395f95f52295c977ca25b7391780a8be017c83` · 38 source lines.

[Source](../../../examples/rag.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Local embedding ingestion followed by source-cited extracted retrieval."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from ai_fabric import FabricClient, FabricConfig
```

Import `FabricClient, FabricConfig` from `ai_fabric`. At module initialization.

### Line 4

```text
from ai_fabric.embeddings import LocalEmbedder
```

Import `LocalEmbedder` from `ai_fabric.embeddings`. At module initialization.

### Line 5

```text
from ai_fabric.rag import ExtractiveRag
```

Import `ExtractiveRag` from `ai_fabric.rag`. At module initialization.

### Line 6

```text
from ai_fabric.types import Document
```

Import `Document` from `ai_fabric.types`. At module initialization.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text
CORPUS = [
```

Set `CORPUS` from `&#91;     ("vector", "Vector retrieval ranks documents by similarity between numerical embeddings."),     ("feature", "Historical features require both event time and availability time cutoffs."),     ("stream", "Kafka replay is at least once; stable document identifiers resolve duplicates."), &#93;`. At module initialization.

### Line 9

```text
    ("vector", "Vector retrieval ranks documents by similarity between numerical embeddings."),
```

Set `CORPUS` from `&#91;     ("vector", "Vector retrieval ranks documents by similarity between numerical embeddings."),     ("feature", "Historical features require both event time and availability time cutoffs."),     ("stream", "Kafka replay is at least once; stable document identifiers resolve duplicates."), &#93;`. At module initialization.

### Line 10

```text
    ("feature", "Historical features require both event time and availability time cutoffs."),
```

Set `CORPUS` from `&#91;     ("vector", "Vector retrieval ranks documents by similarity between numerical embeddings."),     ("feature", "Historical features require both event time and availability time cutoffs."),     ("stream", "Kafka replay is at least once; stable document identifiers resolve duplicates."), &#93;`. At module initialization.

### Line 11

```text
    ("stream", "Kafka replay is at least once; stable document identifiers resolve duplicates."),
```

Set `CORPUS` from `&#91;     ("vector", "Vector retrieval ranks documents by similarity between numerical embeddings."),     ("feature", "Historical features require both event time and availability time cutoffs."),     ("stream", "Kafka replay is at least once; stable document identifiers resolve duplicates."), &#93;`. At module initialization.

### Line 12

```text
]
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text

```

Separate logical steps without changing execution.

### Line 15

```text
def main() -> None:
```

Define `main()` with return type `None`.

### Line 16

```text
    embedder = LocalEmbedder()
```

Set `embedder` from `LocalEmbedder()`. Within `main`.

### Line 17

```text
    vectors = embedder.embed([text for _, text in CORPUS])
```

Set `vectors` from `embedder.embed(&#91;text for _, text in CORPUS&#93;)`. Within `main`.

### Line 18

```text
    with FabricClient(FabricConfig.from_env()) as client:
```

Enter resource context `FabricClient(FabricConfig.from_env())` and run its cleanup on exit. Within `main`.

### Line 19

```text
        client.insert_documents(
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 20

```text
            [
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 21

```text
                Document(
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 22

```text
                    tenant_id=client.config.tenant_id,
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 23

```text
                    document_id=doc_id,
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 24

```text
                    text=text,
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 25

```text
                    embedding=vector,
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 26

```text
                    model_version=client.config.model_version,
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 27

```text
                    metadata={"source": "project-authored-demo"},
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 28

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 29

```text
                for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)
```

Evaluate `client.insert_documents(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id=doc_id,                     text=text,                     embedding=vector,                     model_version=client.config.model_version,                     metadata={"source": "project-authored-demo"},                 )                 for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 30

```text
            ]
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 31

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 32

```text
        query = embedder.embed(["How do historical features prevent future data leakage?"])[0]
```

Set `query` from `embedder.embed(&#91;"How do historical features prevent future data leakage?"&#93;)&#91;0&#93;`. Within `main`.

### Line 33

```text
        answer = ExtractiveRag(client).answer(query, k=2)
```

Set `answer` from `ExtractiveRag(client).answer(query, k=2)`. Within `main`.

### Line 34

```text
        print(answer.model_dump_json(indent=2))
```

Evaluate `print(answer.model_dump_json(indent=2))` for its documented operation or side effect. Within `main`.

### Line 35

```text

```

Separate logical steps without changing execution.

### Line 36

```text

```

Separate logical steps without changing execution.

### Line 37

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 38

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. At module initialization.
