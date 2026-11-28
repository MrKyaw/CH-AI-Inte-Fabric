"""Actual framework interfaces using the same local CPU embedding provider."""

from langchain_core.embeddings import Embeddings
from llama_index.core.schema import TextNode
from llama_index.core.vector_stores.types import VectorStoreQuery

from ai_fabric import FabricClient, FabricConfig
from ai_fabric.adapters.langchain import FabricVectorStore as LangChainStore
from ai_fabric.adapters.llamaindex import FabricVectorStore as LlamaStore
from ai_fabric.embeddings import LocalEmbedder


class LocalLangChainEmbeddings(Embeddings):
    def __init__(self) -> None:
        self._embedder = LocalEmbedder()

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self._embedder.embed(texts)

    def embed_query(self, text: str) -> list[float]:
        return self.embed_documents([text])[0]


def main() -> None:
    embedding = LocalLangChainEmbeddings()
    with FabricClient(FabricConfig.from_env()) as client:
        langchain = LangChainStore(client, embedding)
        langchain.add_texts(["Features use point-in-time joins."], ids=["langchain-example"])
        print(langchain.as_retriever(search_kwargs={"k": 1}).invoke("historical feature joins"))
        llama = LlamaStore(client)
        llama.add(
            [
                TextNode(
                    id_="llama-example",
                    text="Vectors enable semantic retrieval.",
                    embedding=embedding.embed_query("Vectors enable semantic retrieval."),
                )
            ]
        )
        print(
            llama.query(
                VectorStoreQuery(
                    query_embedding=embedding.embed_query("semantic retrieval"), similarity_top_k=1
                )
            )
        )


if __name__ == "__main__":
    main()
