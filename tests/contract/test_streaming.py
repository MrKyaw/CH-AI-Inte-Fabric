"""Transport failures establish acknowledgement and replay safety, not broker fidelity."""

from types import SimpleNamespace
from typing import Any

import pytest

from ai_fabric.errors import AmbiguousWriteError, FabricError
from ai_fabric.streaming import publish_documents, replay_documents
from ai_fabric.types import Document


def document() -> Document:
    return Document(
        tenant_id="demo", document_id="stable", text="payload", embedding=[1], model_version="test"
    )


def test_publisher_requires_delivery_acknowledgement(monkeypatch: pytest.MonkeyPatch) -> None:
    import confluent_kafka

    calls: list[str] = []

    class Producer:
        def __init__(self, config: dict[str, Any]) -> None:
            assert config["enable.idempotence"] is True

        def produce(self, topic: str, **kwargs: Any) -> None:
            assert kwargs["key"] == b"demo:stable:0"
            assert Document.model_validate_json(kwargs["value"]).document_id == "stable"
            calls.append("produce")
            kwargs["on_delivery"](None, None)

        def poll(self, timeout: float) -> None:
            calls.append("poll")

        def flush(self, timeout: float) -> int:
            calls.append("flush")
            return 0

    monkeypatch.setattr(confluent_kafka, "Producer", Producer)
    assert publish_documents([document()]) == 1
    assert calls == ["produce", "poll", "flush"]
    monkeypatch.setattr(Producer, "flush", lambda self, timeout: 1)
    with pytest.raises(FabricError, match="ambiguous"):
        publish_documents([document()])
    with pytest.raises(ValueError):
        publish_documents([], timeout=0)


def test_consumer_commits_only_after_database_ack_and_closes(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import confluent_kafka

    calls: list[str] = []
    messages = [SimpleNamespace(error=lambda: None, value=lambda: document().model_dump_json())]

    class Consumer:
        def __init__(self, config: dict[str, Any]) -> None:
            assert config["enable.auto.commit"] is False
            assert config["enable.auto.offset.store"] is False

        def subscribe(self, topics: list[str]) -> None:
            calls.append("subscribe")

        def poll(self, timeout: float) -> Any:
            return messages.pop(0)

        def commit(self, **kwargs: Any) -> None:
            assert kwargs["asynchronous"] is False
            calls.append("commit")

        def close(self) -> None:
            calls.append("close")

    monkeypatch.setattr(confluent_kafka, "Consumer", Consumer)
    client: Any = SimpleNamespace(insert_documents=lambda docs: calls.append("database_ack"))
    assert replay_documents(client, max_messages=1) == 1
    assert calls == ["subscribe", "database_ack", "commit", "close"]
    calls.clear()
    messages.append(SimpleNamespace(error=lambda: None, value=lambda: b"not valid JSON"))
    with pytest.raises(FabricError, match="schema"):
        replay_documents(client, max_messages=1)
    assert calls == ["subscribe", "close"]
    calls.clear()
    messages.append(SimpleNamespace(error=lambda: None, value=lambda: document().model_dump_json()))

    def uncertain_write(docs: list[Document]) -> None:
        calls.append("write_attempt")
        raise AmbiguousWriteError("uncertain")

    client.insert_documents = uncertain_write
    with pytest.raises(AmbiguousWriteError):
        replay_documents(client, max_messages=1)
    assert calls == ["subscribe", "write_attempt", "close"]
    with pytest.raises(ValueError):
        replay_documents(client, max_messages=0)


@pytest.mark.parametrize("payload", [None, b"{}"])
def test_invalid_broker_records_never_commit(
    monkeypatch: pytest.MonkeyPatch, payload: bytes | None
) -> None:
    import confluent_kafka

    calls: list[str] = []
    consumer = SimpleNamespace(
        subscribe=lambda topics: None,
        poll=lambda timeout: SimpleNamespace(error=lambda: None, value=lambda: payload),
        commit=lambda **kwargs: calls.append("commit"),
        close=lambda: calls.append("close"),
    )
    monkeypatch.setattr(confluent_kafka, "Consumer", lambda config: consumer)
    client: Any = SimpleNamespace(insert_documents=lambda docs: calls.append("write"))
    with pytest.raises(FabricError):
        replay_documents(client, max_messages=1)
    assert calls == ["close"]


def test_publisher_reports_callback_failure_and_local_queue_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import confluent_kafka

    producer = SimpleNamespace(
        produce=lambda topic, **kwargs: kwargs["on_delivery"]("broker error", None),
        poll=lambda timeout: None,
        flush=lambda timeout: 0,
    )
    monkeypatch.setattr(confluent_kafka, "Producer", lambda config: producer)
    with pytest.raises(FabricError, match="acknowledgement incomplete"):
        publish_documents([document()])

    def exhausted(*args: Any, **kwargs: Any) -> None:
        raise BufferError("private transport details")

    producer.produce = exhausted
    with pytest.raises(FabricError, match="delivery may be incomplete") as error:
        publish_documents([document()])
    assert "private" not in str(error.value)
