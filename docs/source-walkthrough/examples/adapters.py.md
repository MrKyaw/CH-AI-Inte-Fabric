# `examples/adapters.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `c9b6d85b6e6ee212c4d802c0e58dedfa82f8e0379a85df4b06b47fdda42227c0` · 50 source lines.

[Source](../../../examples/adapters.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Actual framework interfaces using the same local CPU embedding provider."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from langchain_core.embeddings import Embeddings
```

Import `Embeddings` from `langchain_core.embeddings`. At module initialization.

### Line 4

```text
from llama_index.core.schema import TextNode
```

Import `TextNode` from `llama_index.core.schema`. At module initialization.

### Line 5

```text
from llama_index.core.vector_stores.types import VectorStoreQuery
```

Import `VectorStoreQuery` from `llama_index.core.vector_stores.types`. At module initialization.

### Line 6

```text

```

Separate logical steps without changing execution.

### Line 7

```text
from ai_fabric import FabricClient, FabricConfig
```

Import `FabricClient, FabricConfig` from `ai_fabric`. At module initialization.

### Line 8

```text
from ai_fabric.adapters.langchain import FabricVectorStore as LangChainStore
```

Import `FabricVectorStore` from `ai_fabric.adapters.langchain`. At module initialization.

### Line 9

```text
from ai_fabric.adapters.llamaindex import FabricVectorStore as LlamaStore
```

Import `FabricVectorStore` from `ai_fabric.adapters.llamaindex`. At module initialization.

### Line 10

```text
from ai_fabric.embeddings import LocalEmbedder
```

Import `LocalEmbedder` from `ai_fabric.embeddings`. At module initialization.

### Line 11

```text

```

Separate logical steps without changing execution.

### Line 12

```text

```

Separate logical steps without changing execution.

### Line 13

```text
class LocalLangChainEmbeddings(Embeddings):
```

Define `LocalLangChainEmbeddings` with base contract `Embeddings`.

### Line 14

```text
    def __init__(self) -> None:
```

Define `__init__(self)` with return type `None`.

### Line 15

```text
        self._embedder = LocalEmbedder()
```

Set `self._embedder` from `LocalEmbedder()`. Within `__init__`.

### Line 16

```text

```

Separate logical steps without changing execution.

### Line 17

```text
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
```

Define `embed_documents(self, texts: list&#91;str&#93;)` with return type `list&#91;list&#91;float&#93;&#93;`.

### Line 18

```text
        return self._embedder.embed(texts)
```

Return `self._embedder.embed(texts)` to the caller. Within `embed_documents`.

### Line 19

```text

```

Separate logical steps without changing execution.

### Line 20

```text
    def embed_query(self, text: str) -> list[float]:
```

Define `embed_query(self, text: str)` with return type `list&#91;float&#93;`.

### Line 21

```text
        return self.embed_documents([text])[0]
```

Return `self.embed_documents(&#91;text&#93;)&#91;0&#93;` to the caller. Within `embed_query`.

### Line 22

```text

```

Separate logical steps without changing execution.

### Line 23

```text

```

Separate logical steps without changing execution.

### Line 24

```text
def main() -> None:
```

Define `main()` with return type `None`.

### Line 25

```text
    embedding = LocalLangChainEmbeddings()
```

Set `embedding` from `LocalLangChainEmbeddings()`. Within `main`.

### Line 26

```text
    with FabricClient(FabricConfig.from_env()) as client:
```

Enter resource context `FabricClient(FabricConfig.from_env())` and run its cleanup on exit. Within `main`.

### Line 27

```text
        langchain = LangChainStore(client, embedding)
```

Set `langchain` from `LangChainStore(client, embedding)`. Within `main`.

### Line 28

```text
        langchain.add_texts(["Features use point-in-time joins."], ids=["langchain-example"])
```

Evaluate `langchain.add_texts(&#91;"Features use point-in-time joins."&#93;, ids=&#91;"langchain-example"&#93;)` for its documented operation or side effect. Within `main`.

### Line 29

```text
        print(langchain.as_retriever(search_kwargs={"k": 1}).invoke("historical feature joins"))
```

Evaluate `print(langchain.as_retriever(search_kwargs={"k": 1}).invoke("historical feature joins"))` for its documented operation or side effect. Within `main`.

### Line 30

```text
        llama = LlamaStore(client)
```

Set `llama` from `LlamaStore(client)`. Within `main`.

### Line 31

```text
        llama.add(
```

Evaluate `llama.add(             &#91;                 TextNode(                     id_="llama-example",                     text="Vectors enable semantic retrieval.",                     embedding=embedding.embed_query("Vectors enable semantic retrieval."),                 )             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 32

```text
            [
```

Evaluate `llama.add(             &#91;                 TextNode(                     id_="llama-example",                     text="Vectors enable semantic retrieval.",                     embedding=embedding.embed_query("Vectors enable semantic retrieval."),                 )             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 33

```text
                TextNode(
```

Evaluate `llama.add(             &#91;                 TextNode(                     id_="llama-example",                     text="Vectors enable semantic retrieval.",                     embedding=embedding.embed_query("Vectors enable semantic retrieval."),                 )             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 34

```text
                    id_="llama-example",
```

Evaluate `llama.add(             &#91;                 TextNode(                     id_="llama-example",                     text="Vectors enable semantic retrieval.",                     embedding=embedding.embed_query("Vectors enable semantic retrieval."),                 )             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 35

```text
                    text="Vectors enable semantic retrieval.",
```

Evaluate `llama.add(             &#91;                 TextNode(                     id_="llama-example",                     text="Vectors enable semantic retrieval.",                     embedding=embedding.embed_query("Vectors enable semantic retrieval."),                 )             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 36

```text
                    embedding=embedding.embed_query("Vectors enable semantic retrieval."),
```

Evaluate `llama.add(             &#91;                 TextNode(                     id_="llama-example",                     text="Vectors enable semantic retrieval.",                     embedding=embedding.embed_query("Vectors enable semantic retrieval."),                 )             &#93;         )` for its documented operation or side effect. Within `main`.

### Line 37

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 38

```text
            ]
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 39

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 40

```text
        print(
```

Evaluate `print(             llama.query(                 VectorStoreQuery(                     query_embedding=embedding.embed_query("semantic retrieval"), similarity_top_k=1                 )             )         )` for its documented operation or side effect. Within `main`.

### Line 41

```text
            llama.query(
```

Evaluate `print(             llama.query(                 VectorStoreQuery(                     query_embedding=embedding.embed_query("semantic retrieval"), similarity_top_k=1                 )             )         )` for its documented operation or side effect. Within `main`.

### Line 42

```text
                VectorStoreQuery(
```

Evaluate `print(             llama.query(                 VectorStoreQuery(                     query_embedding=embedding.embed_query("semantic retrieval"), similarity_top_k=1                 )             )         )` for its documented operation or side effect. Within `main`.

### Line 43

```text
                    query_embedding=embedding.embed_query("semantic retrieval"), similarity_top_k=1
```

Evaluate `print(             llama.query(                 VectorStoreQuery(                     query_embedding=embedding.embed_query("semantic retrieval"), similarity_top_k=1                 )             )         )` for its documented operation or side effect. Within `main`.

### Line 44

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 45

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 46

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 47

```text

```

Separate logical steps without changing execution.

### Line 48

```text

```

Separate logical steps without changing execution.

### Line 49

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 50

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. At module initialization.
