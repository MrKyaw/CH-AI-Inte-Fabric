"""Publish and consume a document through a local Kafka-compatible broker."""

from uuid import uuid4

from ai_fabric import FabricClient, FabricConfig
from ai_fabric.streaming import publish_documents, replay_documents
from ai_fabric.types import Document


def main() -> None:
    config = FabricConfig.from_env()
    document = Document(
        tenant_id=config.tenant_id,
        document_id="stream-example",
        text="A stable identifier survives Kafka replay.",
        embedding=[1.0] + [0.0] * (config.dimensions - 1),
        model_version=config.model_version,
    )
    topic = "fabric-documents"
    print({"published": publish_documents([document], topic=topic)})
    with FabricClient(config) as client:
        count = replay_documents(
            client, topic=topic, group_id=f"fabric-demo-{uuid4()}", max_messages=1
        )
        print({"consumed": count})
        print(
            [hit.model_dump(mode="json") for hit in client.search_vectors(document.embedding, k=1)]
        )


if __name__ == "__main__":
    main()
