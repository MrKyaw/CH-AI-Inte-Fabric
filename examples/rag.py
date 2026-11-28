"""Local embedding ingestion followed by source-cited extracted retrieval."""

from ai_fabric import FabricClient, FabricConfig
from ai_fabric.embeddings import LocalEmbedder
from ai_fabric.rag import ExtractiveRag
from ai_fabric.types import Document

CORPUS = [
    ("vector", "Vector retrieval ranks documents by similarity between numerical embeddings."),
    ("feature", "Historical features require both event time and availability time cutoffs."),
    ("stream", "Kafka replay is at least once; stable document identifiers resolve duplicates."),
]


def main() -> None:
    embedder = LocalEmbedder()
    vectors = embedder.embed([text for _, text in CORPUS])
    with FabricClient(FabricConfig.from_env()) as client:
        client.insert_documents(
            [
                Document(
                    tenant_id=client.config.tenant_id,
                    document_id=doc_id,
                    text=text,
                    embedding=vector,
                    model_version=client.config.model_version,
                    metadata={"source": "project-authored-demo"},
                )
                for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)
            ]
        )
        query = embedder.embed(["How do historical features prevent future data leakage?"])[0]
        answer = ExtractiveRag(client).answer(query, k=2)
        print(answer.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
