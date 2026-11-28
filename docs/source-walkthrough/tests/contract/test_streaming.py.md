# `tests/contract/test_streaming.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `e3e54d629947a3e244eb6daaa16c83b8ee70bf1ea2fb9d5541aea4c2ced4a72f` · 141 source lines.

[Source](../../../../tests/contract/test_streaming.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Transport failures establish acknowledgement and replay safety, not broker fidelity."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from types import SimpleNamespace
```

Import `SimpleNamespace` from `types`. At module initialization.

### Line 4

```text
from typing import Any
```

Import `Any` from `typing`. At module initialization.

### Line 5

```text

```

Separate logical steps without changing execution.

### Line 6

```text
import pytest
```

Load dependencies: `pytest`. At module initialization.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text
from ai_fabric.errors import AmbiguousWriteError, FabricError
```

Import `AmbiguousWriteError, FabricError` from `ai_fabric.errors`. At module initialization.

### Line 9

```text
from ai_fabric.streaming import publish_documents, replay_documents
```

Import `publish_documents, replay_documents` from `ai_fabric.streaming`. At module initialization.

### Line 10

```text
from ai_fabric.types import Document
```

Import `Document` from `ai_fabric.types`. At module initialization.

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
def document() -> Document:
```

Define `document()` with return type `Document`.

### Line 14

```text
    return Document(
```

Return `Document(         tenant_id="demo", document_id="stable", text="payload", embedding=&#91;1&#93;, model_version="test"     )` to the caller. Within `document`.

### Line 15

```text
        tenant_id="demo", document_id="stable", text="payload", embedding=[1], model_version="test"
```

Return `Document(         tenant_id="demo", document_id="stable", text="payload", embedding=&#91;1&#93;, model_version="test"     )` to the caller. Within `document`.

### Line 16

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `document`.

### Line 17

```text

```

Separate logical steps without changing execution.

### Line 18

```text

```

Separate logical steps without changing execution.

### Line 19

```text
def test_publisher_requires_delivery_acknowledgement(monkeypatch: pytest.MonkeyPatch) -> None:
```

Define `test_publisher_requires_delivery_acknowledgement(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 20

```text
    import confluent_kafka
```

Load dependencies: `confluent_kafka`. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 21

```text

```

Separate logical steps without changing execution.

### Line 22

```text
    calls: list[str] = []
```

Declare `calls` as `list&#91;str&#93;` with `&#91;&#93;`. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 23

```text

```

Separate logical steps without changing execution.

### Line 24

```text
    class Producer:
```

Define `Producer` with base contract `object`.

### Line 25

```text
        def __init__(self, config: dict[str, Any]) -> None:
```

Define `__init__(self, config: dict&#91;str, Any&#93;)` with return type `None`.

### Line 26

```text
            assert config["enable.idempotence"] is True
```

Require `config&#91;"enable.idempotence"&#93; is True`; a false result fails this assertion. Within `__init__`.

### Line 27

```text

```

Separate logical steps without changing execution.

### Line 28

```text
        def produce(self, topic: str, **kwargs: Any) -> None:
```

Define `produce(self, topic: str, **kwargs: Any)` with return type `None`.

### Line 29

```text
            assert kwargs["key"] == b"demo:stable:0"
```

Require `kwargs&#91;"key"&#93; == b"demo:stable:0"`; a false result fails this assertion. Within `produce`.

### Line 30

```text
            assert Document.model_validate_json(kwargs["value"]).document_id == "stable"
```

Require `Document.model_validate_json(kwargs&#91;"value"&#93;).document_id == "stable"`; a false result fails this assertion. Within `produce`.

### Line 31

```text
            calls.append("produce")
```

Evaluate `calls.append("produce")` for its documented operation or side effect. Within `produce`.

### Line 32

```text
            kwargs["on_delivery"](None, None)
```

Evaluate `kwargs&#91;"on_delivery"&#93;(None, None)` for its documented operation or side effect. Within `produce`.

### Line 33

```text

```

Separate logical steps without changing execution.

### Line 34

```text
        def poll(self, timeout: float) -> None:
```

Define `poll(self, timeout: float)` with return type `None`.

### Line 35

```text
            calls.append("poll")
```

Evaluate `calls.append("poll")` for its documented operation or side effect. Within `poll`.

### Line 36

```text

```

Separate logical steps without changing execution.

### Line 37

```text
        def flush(self, timeout: float) -> int:
```

Define `flush(self, timeout: float)` with return type `int`.

### Line 38

```text
            calls.append("flush")
```

Evaluate `calls.append("flush")` for its documented operation or side effect. Within `flush`.

### Line 39

```text
            return 0
```

Return `0` to the caller. Within `flush`.

### Line 40

```text

```

Separate logical steps without changing execution.

### Line 41

```text
    monkeypatch.setattr(confluent_kafka, "Producer", Producer)
```

Evaluate `monkeypatch.setattr(confluent_kafka, "Producer", Producer)` for its documented operation or side effect. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 42

```text
    assert publish_documents([document()]) == 1
```

Require `publish_documents(&#91;document()&#93;) == 1`; a false result fails this assertion. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 43

```text
    assert calls == ["produce", "poll", "flush"]
```

Require `calls == &#91;"produce", "poll", "flush"&#93;`; a false result fails this assertion. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 44

```text
    monkeypatch.setattr(Producer, "flush", lambda self, timeout: 1)
```

Evaluate `monkeypatch.setattr(Producer, "flush", lambda self, timeout: 1)` for its documented operation or side effect. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 45

```text
    with pytest.raises(FabricError, match="ambiguous"):
```

Enter resource context `pytest.raises(FabricError, match="ambiguous")` and run its cleanup on exit. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 46

```text
        publish_documents([document()])
```

Evaluate `publish_documents(&#91;document()&#93;)` for its documented operation or side effect. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 47

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 48

```text
        publish_documents([], timeout=0)
```

Evaluate `publish_documents(&#91;&#93;, timeout=0)` for its documented operation or side effect. Within `test_publisher_requires_delivery_acknowledgement`.

### Line 49

```text

```

Separate logical steps without changing execution.

### Line 50

```text

```

Separate logical steps without changing execution.

### Line 51

```text
def test_consumer_commits_only_after_database_ack_and_closes(
```

Define `test_consumer_commits_only_after_database_ack_and_closes(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 52

```text
    monkeypatch: pytest.MonkeyPatch,
```

Define `test_consumer_commits_only_after_database_ack_and_closes(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 53

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 54

```text
    import confluent_kafka
```

Load dependencies: `confluent_kafka`. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 55

```text

```

Separate logical steps without changing execution.

### Line 56

```text
    calls: list[str] = []
```

Declare `calls` as `list&#91;str&#93;` with `&#91;&#93;`. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 57

```text
    messages = [SimpleNamespace(error=lambda: None, value=lambda: document().model_dump_json())]
```

Set `messages` from `&#91;SimpleNamespace(error=lambda: None, value=lambda: document().model_dump_json())&#93;`. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 58

```text

```

Separate logical steps without changing execution.

### Line 59

```text
    class Consumer:
```

Define `Consumer` with base contract `object`.

### Line 60

```text
        def __init__(self, config: dict[str, Any]) -> None:
```

Define `__init__(self, config: dict&#91;str, Any&#93;)` with return type `None`.

### Line 61

```text
            assert config["enable.auto.commit"] is False
```

Require `config&#91;"enable.auto.commit"&#93; is False`; a false result fails this assertion. Within `__init__`.

### Line 62

```text
            assert config["enable.auto.offset.store"] is False
```

Require `config&#91;"enable.auto.offset.store"&#93; is False`; a false result fails this assertion. Within `__init__`.

### Line 63

```text

```

Separate logical steps without changing execution.

### Line 64

```text
        def subscribe(self, topics: list[str]) -> None:
```

Define `subscribe(self, topics: list&#91;str&#93;)` with return type `None`.

### Line 65

```text
            calls.append("subscribe")
```

Evaluate `calls.append("subscribe")` for its documented operation or side effect. Within `subscribe`.

### Line 66

```text

```

Separate logical steps without changing execution.

### Line 67

```text
        def poll(self, timeout: float) -> Any:
```

Define `poll(self, timeout: float)` with return type `Any`.

### Line 68

```text
            return messages.pop(0)
```

Return `messages.pop(0)` to the caller. Within `poll`.

### Line 69

```text

```

Separate logical steps without changing execution.

### Line 70

```text
        def commit(self, **kwargs: Any) -> None:
```

Define `commit(self, **kwargs: Any)` with return type `None`.

### Line 71

```text
            assert kwargs["asynchronous"] is False
```

Require `kwargs&#91;"asynchronous"&#93; is False`; a false result fails this assertion. Within `commit`.

### Line 72

```text
            calls.append("commit")
```

Evaluate `calls.append("commit")` for its documented operation or side effect. Within `commit`.

### Line 73

```text

```

Separate logical steps without changing execution.

### Line 74

```text
        def close(self) -> None:
```

Define `close(self)` with return type `None`.

### Line 75

```text
            calls.append("close")
```

Evaluate `calls.append("close")` for its documented operation or side effect. Within `close`.

### Line 76

```text

```

Separate logical steps without changing execution.

### Line 77

```text
    monkeypatch.setattr(confluent_kafka, "Consumer", Consumer)
```

Evaluate `monkeypatch.setattr(confluent_kafka, "Consumer", Consumer)` for its documented operation or side effect. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 78

```text
    client: Any = SimpleNamespace(insert_documents=lambda docs: calls.append("database_ack"))
```

Declare `client` as `Any` with `SimpleNamespace(insert_documents=lambda docs: calls.append("database_ack"))`. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 79

```text
    assert replay_documents(client, max_messages=1) == 1
```

Require `replay_documents(client, max_messages=1) == 1`; a false result fails this assertion. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 80

```text
    assert calls == ["subscribe", "database_ack", "commit", "close"]
```

Require `calls == &#91;"subscribe", "database_ack", "commit", "close"&#93;`; a false result fails this assertion. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 81

```text
    calls.clear()
```

Evaluate `calls.clear()` for its documented operation or side effect. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 82

```text
    messages.append(SimpleNamespace(error=lambda: None, value=lambda: b"not valid JSON"))
```

Evaluate `messages.append(SimpleNamespace(error=lambda: None, value=lambda: b"not valid JSON"))` for its documented operation or side effect. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 83

```text
    with pytest.raises(FabricError, match="schema"):
```

Enter resource context `pytest.raises(FabricError, match="schema")` and run its cleanup on exit. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 84

```text
        replay_documents(client, max_messages=1)
```

Evaluate `replay_documents(client, max_messages=1)` for its documented operation or side effect. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 85

```text
    assert calls == ["subscribe", "close"]
```

Require `calls == &#91;"subscribe", "close"&#93;`; a false result fails this assertion. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 86

```text
    calls.clear()
```

Evaluate `calls.clear()` for its documented operation or side effect. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 87

```text
    messages.append(SimpleNamespace(error=lambda: None, value=lambda: document().model_dump_json()))
```

Evaluate `messages.append(SimpleNamespace(error=lambda: None, value=lambda: document().model_dump_json()))` for its documented operation or side effect. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 88

```text

```

Separate logical steps without changing execution.

### Line 89

```text
    def uncertain_write(docs: list[Document]) -> None:
```

Define `uncertain_write(docs: list&#91;Document&#93;)` with return type `None`.

### Line 90

```text
        calls.append("write_attempt")
```

Evaluate `calls.append("write_attempt")` for its documented operation or side effect. Within `uncertain_write`.

### Line 91

```text
        raise AmbiguousWriteError("uncertain")
```

Stop this path with `AmbiguousWriteError("uncertain")`; preserve the failure rather than reporting success. Within `uncertain_write`.

### Line 92

```text

```

Separate logical steps without changing execution.

### Line 93

```text
    client.insert_documents = uncertain_write
```

Set `client.insert_documents` from `uncertain_write`. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 94

```text
    with pytest.raises(AmbiguousWriteError):
```

Enter resource context `pytest.raises(AmbiguousWriteError)` and run its cleanup on exit. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 95

```text
        replay_documents(client, max_messages=1)
```

Evaluate `replay_documents(client, max_messages=1)` for its documented operation or side effect. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 96

```text
    assert calls == ["subscribe", "write_attempt", "close"]
```

Require `calls == &#91;"subscribe", "write_attempt", "close"&#93;`; a false result fails this assertion. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 97

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 98

```text
        replay_documents(client, max_messages=0)
```

Evaluate `replay_documents(client, max_messages=0)` for its documented operation or side effect. Within `test_consumer_commits_only_after_database_ack_and_closes`.

### Line 99

```text

```

Separate logical steps without changing execution.

### Line 100

```text

```

Separate logical steps without changing execution.

### Line 101

```text
@pytest.mark.parametrize("payload", [None, b"{}"])
```

Complete Python expression syntax used by the surrounding operation.

### Line 102

```text
def test_invalid_broker_records_never_commit(
```

Define `test_invalid_broker_records_never_commit(monkeypatch: pytest.MonkeyPatch, payload: bytes | None)` with return type `None`.

### Line 103

```text
    monkeypatch: pytest.MonkeyPatch, payload: bytes | None
```

Define `test_invalid_broker_records_never_commit(monkeypatch: pytest.MonkeyPatch, payload: bytes | None)` with return type `None`.

### Line 104

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_invalid_broker_records_never_commit`.

### Line 105

```text
    import confluent_kafka
```

Load dependencies: `confluent_kafka`. Within `test_invalid_broker_records_never_commit`.

### Line 106

```text

```

Separate logical steps without changing execution.

### Line 107

```text
    calls: list[str] = []
```

Declare `calls` as `list&#91;str&#93;` with `&#91;&#93;`. Within `test_invalid_broker_records_never_commit`.

### Line 108

```text
    consumer = SimpleNamespace(
```

Set `consumer` from `SimpleNamespace(         subscribe=lambda topics: None,         poll=lambda timeout: SimpleNamespace(error=lambda: None, value=lambda: payload),         commit=lambda **kwargs: calls.append("commit"),         close=lambda: calls.append("close"),     )`. Within `test_invalid_broker_records_never_commit`.

### Line 109

```text
        subscribe=lambda topics: None,
```

Set `consumer` from `SimpleNamespace(         subscribe=lambda topics: None,         poll=lambda timeout: SimpleNamespace(error=lambda: None, value=lambda: payload),         commit=lambda **kwargs: calls.append("commit"),         close=lambda: calls.append("close"),     )`. Within `test_invalid_broker_records_never_commit`.

### Line 110

```text
        poll=lambda timeout: SimpleNamespace(error=lambda: None, value=lambda: payload),
```

Set `consumer` from `SimpleNamespace(         subscribe=lambda topics: None,         poll=lambda timeout: SimpleNamespace(error=lambda: None, value=lambda: payload),         commit=lambda **kwargs: calls.append("commit"),         close=lambda: calls.append("close"),     )`. Within `test_invalid_broker_records_never_commit`.

### Line 111

```text
        commit=lambda **kwargs: calls.append("commit"),
```

Set `consumer` from `SimpleNamespace(         subscribe=lambda topics: None,         poll=lambda timeout: SimpleNamespace(error=lambda: None, value=lambda: payload),         commit=lambda **kwargs: calls.append("commit"),         close=lambda: calls.append("close"),     )`. Within `test_invalid_broker_records_never_commit`.

### Line 112

```text
        close=lambda: calls.append("close"),
```

Set `consumer` from `SimpleNamespace(         subscribe=lambda topics: None,         poll=lambda timeout: SimpleNamespace(error=lambda: None, value=lambda: payload),         commit=lambda **kwargs: calls.append("commit"),         close=lambda: calls.append("close"),     )`. Within `test_invalid_broker_records_never_commit`.

### Line 113

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_invalid_broker_records_never_commit`.

### Line 114

```text
    monkeypatch.setattr(confluent_kafka, "Consumer", lambda config: consumer)
```

Evaluate `monkeypatch.setattr(confluent_kafka, "Consumer", lambda config: consumer)` for its documented operation or side effect. Within `test_invalid_broker_records_never_commit`.

### Line 115

```text
    client: Any = SimpleNamespace(insert_documents=lambda docs: calls.append("write"))
```

Declare `client` as `Any` with `SimpleNamespace(insert_documents=lambda docs: calls.append("write"))`. Within `test_invalid_broker_records_never_commit`.

### Line 116

```text
    with pytest.raises(FabricError):
```

Enter resource context `pytest.raises(FabricError)` and run its cleanup on exit. Within `test_invalid_broker_records_never_commit`.

### Line 117

```text
        replay_documents(client, max_messages=1)
```

Evaluate `replay_documents(client, max_messages=1)` for its documented operation or side effect. Within `test_invalid_broker_records_never_commit`.

### Line 118

```text
    assert calls == ["close"]
```

Require `calls == &#91;"close"&#93;`; a false result fails this assertion. Within `test_invalid_broker_records_never_commit`.

### Line 119

```text

```

Separate logical steps without changing execution.

### Line 120

```text

```

Separate logical steps without changing execution.

### Line 121

```text
def test_publisher_reports_callback_failure_and_local_queue_error(
```

Define `test_publisher_reports_callback_failure_and_local_queue_error(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 122

```text
    monkeypatch: pytest.MonkeyPatch,
```

Define `test_publisher_reports_callback_failure_and_local_queue_error(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 123

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 124

```text
    import confluent_kafka
```

Load dependencies: `confluent_kafka`. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 125

```text

```

Separate logical steps without changing execution.

### Line 126

```text
    producer = SimpleNamespace(
```

Set `producer` from `SimpleNamespace(         produce=lambda topic, **kwargs: kwargs&#91;"on_delivery"&#93;("broker error", None),         poll=lambda timeout: None,         flush=lambda timeout: 0,     )`. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 127

```text
        produce=lambda topic, **kwargs: kwargs["on_delivery"]("broker error", None),
```

Set `producer` from `SimpleNamespace(         produce=lambda topic, **kwargs: kwargs&#91;"on_delivery"&#93;("broker error", None),         poll=lambda timeout: None,         flush=lambda timeout: 0,     )`. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 128

```text
        poll=lambda timeout: None,
```

Set `producer` from `SimpleNamespace(         produce=lambda topic, **kwargs: kwargs&#91;"on_delivery"&#93;("broker error", None),         poll=lambda timeout: None,         flush=lambda timeout: 0,     )`. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 129

```text
        flush=lambda timeout: 0,
```

Set `producer` from `SimpleNamespace(         produce=lambda topic, **kwargs: kwargs&#91;"on_delivery"&#93;("broker error", None),         poll=lambda timeout: None,         flush=lambda timeout: 0,     )`. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 130

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 131

```text
    monkeypatch.setattr(confluent_kafka, "Producer", lambda config: producer)
```

Evaluate `monkeypatch.setattr(confluent_kafka, "Producer", lambda config: producer)` for its documented operation or side effect. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 132

```text
    with pytest.raises(FabricError, match="acknowledgement incomplete"):
```

Enter resource context `pytest.raises(FabricError, match="acknowledgement incomplete")` and run its cleanup on exit. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 133

```text
        publish_documents([document()])
```

Evaluate `publish_documents(&#91;document()&#93;)` for its documented operation or side effect. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 134

```text

```

Separate logical steps without changing execution.

### Line 135

```text
    def exhausted(*args: Any, **kwargs: Any) -> None:
```

Define `exhausted(*args: Any, **kwargs: Any)` with return type `None`.

### Line 136

```text
        raise BufferError("private transport details")
```

Stop this path with `BufferError("private transport details")`; preserve the failure rather than reporting success. Within `exhausted`.

### Line 137

```text

```

Separate logical steps without changing execution.

### Line 138

```text
    producer.produce = exhausted
```

Set `producer.produce` from `exhausted`. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 139

```text
    with pytest.raises(FabricError, match="delivery may be incomplete") as error:
```

Enter resource context `pytest.raises(FabricError, match="delivery may be incomplete")` and run its cleanup on exit. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 140

```text
        publish_documents([document()])
```

Evaluate `publish_documents(&#91;document()&#93;)` for its documented operation or side effect. Within `test_publisher_reports_callback_failure_and_local_queue_error`.

### Line 141

```text
    assert "private" not in str(error.value)
```

Require `"private" not in str(error.value)`; a false result fails this assertion. Within `test_publisher_reports_callback_failure_and_local_queue_error`.
