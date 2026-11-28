"""Reproducible local-model retrieval evaluation with raw source IDs and scores."""

import json
from pathlib import Path

from ai_fabric import FabricClient, FabricConfig
from ai_fabric.embeddings import DIMENSIONS, MODEL_VERSION, LocalEmbedder
from ai_fabric.rag import ExtractiveRag
from ai_fabric.types import Document

CORPUS = [
    (
        "features",
        "Historical feature joins prevent future data leakage using event and "
        "availability time cutoffs.",
    ),
    (
        "streaming",
        "Kafka transports messages through topics from producers to consumers. "
        "Consumers acknowledge offsets after durable processing.",
    ),
    (
        "retrieval",
        "Semantic retrieval compares numerical document embeddings using cosine "
        "similarity and returns source identifiers.",
    ),
    (
        "tenants",
        "Tenant authorization isolates each customer's documents and features. "
        "Server-side policies prevent cross-tenant data access.",
    ),
]
QUESTIONS = [
    ("How do historical feature joins avoid future data leakage?", "features"),
    ("How do Kafka producers deliver messages to consumers?", "streaming"),
    ("How does semantic search rank embeddings?", "retrieval"),
    ("How are different customers' documents kept isolated?", "tenants"),
]


def main() -> None:
    embedder = LocalEmbedder()
    vectors = embedder.embed([text for _, text in CORPUS])
    queries = embedder.embed([question for question, _ in QUESTIONS])
    config = FabricConfig.from_env().model_copy(
        update={"dimensions": DIMENSIONS, "model_version": MODEL_VERSION}
    )
    records = []
    with FabricClient(config) as client:
        client.insert_documents(
            [
                Document(
                    tenant_id=config.tenant_id,
                    document_id=f"rag-eval-{doc_id}",
                    text=text,
                    embedding=vector,
                    model_version=MODEL_VERSION,
                    metadata={"evaluation": "rag-v1"},
                )
                for (doc_id, text), vector in zip(CORPUS, vectors, strict=True)
            ]
        )
        for (question, expected), vector in zip(QUESTIONS, queries, strict=True):
            result = ExtractiveRag(client).answer(vector, k=3, metadata={"evaluation": "rag-v1"})
            sources = [hit.document.document_id for hit in result.sources]
            records.append(
                {
                    "question": question,
                    "expected": f"rag-eval-{expected}",
                    "retrieved": sources,
                    "scores": [hit.score for hit in result.sources],
                    "hit_at_1": bool(sources and sources[0] == f"rag-eval-{expected}"),
                    "hit_at_3": f"rag-eval-{expected}" in sources,
                }
            )
    report = {
        "dataset": "project-authored-rag-v1",
        "model": MODEL_VERSION,
        "dimensions": DIMENSIONS,
        "corpus": CORPUS,
        "queries": records,
        "hit_at_1": sum(row["hit_at_1"] for row in records) / len(records),
        "hit_at_3": sum(row["hit_at_3"] for row in records) / len(records),
        "limitations": "Four synthetic questions; no general quality claim.",
    }
    output = Path(".runtime/rag-evaluation.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(
        json.dumps(
            {"output": str(output), "hit_at_1": report["hit_at_1"], "hit_at_3": report["hit_at_3"]}
        )
    )


if __name__ == "__main__":
    main()
