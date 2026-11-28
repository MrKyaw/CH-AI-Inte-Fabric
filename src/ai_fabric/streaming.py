"""Bounded Kafka replay with acknowledgement-before-offset-commit semantics."""

from __future__ import annotations

import json
from time import monotonic
from typing import TYPE_CHECKING, Any

from ai_fabric.errors import FabricError
from ai_fabric.types import Document

if TYPE_CHECKING:
    from ai_fabric.client import FabricClient


def publish_documents(
    documents: list[Document],
    *,
    bootstrap_servers: str = "127.0.0.1:19092",
    topic: str = "fabric-documents",
    timeout: float = 15,
) -> int:
    """Return only after broker acknowledgements; IDs/versions must survive replay."""
    try:
        from confluent_kafka import Producer
    except ImportError:
        raise FabricError("install the streaming extra to publish Kafka documents") from None

    if not 0 < timeout <= 300 or len(documents) > 10_000:
        raise ValueError("timeout must be in (0,300] and publish batch at most 10000 documents")
    producer = Producer(
        {
            "bootstrap.servers": bootstrap_servers,
            "enable.idempotence": True,
            "message.timeout.ms": int(timeout * 1000),
            "queue.buffering.max.messages": 10_000,
        }
    )
    errors: list[object] = []

    def delivered(error: Any, message: Any) -> None:
        if error is not None:
            errors.append(error)

    try:
        for document in documents:
            key = f"{document.tenant_id}:{document.document_id}:{document.chunk_id}"
            producer.produce(
                topic,
                key=key.encode(),
                value=document.model_dump_json().encode(),
                on_delivery=delivered,
            )
            producer.poll(0)
        remaining = producer.flush(timeout)
    except Exception:
        raise FabricError("Kafka publish failed; delivery may be incomplete") from None
    if remaining or errors:
        raise FabricError("Kafka publish acknowledgement incomplete; outcome may be ambiguous")
    return len(documents)


def replay_documents(
    client: FabricClient,
    *,
    bootstrap_servers: str = "127.0.0.1:19092",
    topic: str = "fabric-documents",
    group_id: str = "fabric-demo",
    max_messages: int = 100,
    timeout: float = 15,
) -> int:
    """Commit each offset after database acknowledgement; duplicates are possible.

    Invalid records, tenant violations, or uncertain writes stop without committing
    that record. Replaying from a new group reuses document IDs and version fields.
    """
    try:
        from confluent_kafka import Consumer
    except ImportError:
        raise FabricError("install the streaming extra to replay Kafka documents") from None

    if not 1 <= max_messages <= 10_000 or not 0 < timeout <= 300:
        raise ValueError("max_messages must be 1–10000 and timeout in (0,300]")
    consumer = Consumer(
        {
            "bootstrap.servers": bootstrap_servers,
            "group.id": group_id,
            "auto.offset.reset": "earliest",
            "enable.auto.commit": False,
            "enable.auto.offset.store": False,
            "socket.timeout.ms": max(1000, int(timeout * 1000)),
        }
    )
    deadline = monotonic() + timeout
    completed = 0
    try:
        consumer.subscribe([topic])
        while completed < max_messages and monotonic() < deadline:
            message = consumer.poll(min(0.5, max(0, deadline - monotonic())))
            if message is None:
                continue
            if message.error() is not None:
                raise FabricError("Kafka consumer returned a broker error")
            payload = message.value()
            if payload is None:
                raise FabricError("Kafka tombstones are not document insertions")
            try:
                document = Document.model_validate(json.loads(payload))
            except (ValueError, TypeError):
                raise FabricError("Kafka record does not match the document schema") from None
            client.insert_documents([document])
            consumer.commit(message=message, asynchronous=False)
            completed += 1
    finally:
        consumer.close()
    return completed
