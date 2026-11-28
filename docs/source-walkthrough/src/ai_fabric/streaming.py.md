# `src/ai_fabric/streaming.py`

Generated; edit the source or generator, then regenerate.

Purpose: bounded at-least-once event ingestion.

SHA-256: `d292a476012fc83bd905ef26a14552c9db1c1752bd43f8aec076d2491841ab5d` · 116 source lines.

[Source](../../../../src/ai_fabric/streaming.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Bounded Kafka replay with acknowledgement-before-offset-commit semantics."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from __future__ import annotations
```

Import `annotations` from `__future__`. At module initialization.

### Line 4

```text

```

Separate logical steps without changing execution.

### Line 5

```text
import json
```

Load dependencies: `json`. At module initialization.

### Line 6

```text
from time import monotonic
```

Import `monotonic` from `time`. At module initialization.

### Line 7

```text
from typing import TYPE_CHECKING, Any
```

Import `TYPE_CHECKING, Any` from `typing`. At module initialization.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text
from ai_fabric.errors import FabricError
```

Import `FabricError` from `ai_fabric.errors`. At module initialization.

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
if TYPE_CHECKING:
```

Select the branch using `TYPE_CHECKING`. At module initialization.

### Line 13

```text
    from ai_fabric.client import FabricClient
```

Import `FabricClient` from `ai_fabric.client`. At module initialization.

### Line 14

```text

```

Separate logical steps without changing execution.

### Line 15

```text

```

Separate logical steps without changing execution.

### Line 16

```text
def publish_documents(
```

Define `publish_documents(documents: list&#91;Document&#93;, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', timeout: float=15)` with return type `int`.

### Line 17

```text
    documents: list[Document],
```

Define `publish_documents(documents: list&#91;Document&#93;, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', timeout: float=15)` with return type `int`.

### Line 18

```text
    *,
```

Define `publish_documents(documents: list&#91;Document&#93;, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', timeout: float=15)` with return type `int`.

### Line 19

```text
    bootstrap_servers: str = "127.0.0.1:19092",
```

Define `publish_documents(documents: list&#91;Document&#93;, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', timeout: float=15)` with return type `int`.

### Line 20

```text
    topic: str = "fabric-documents",
```

Define `publish_documents(documents: list&#91;Document&#93;, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', timeout: float=15)` with return type `int`.

### Line 21

```text
    timeout: float = 15,
```

Define `publish_documents(documents: list&#91;Document&#93;, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', timeout: float=15)` with return type `int`.

### Line 22

```text
) -> int:
```

Close the multi-line expression for the surrounding statement. Within `publish_documents`.

### Line 23

```text
    """Return only after broker acknowledgements; IDs/versions must survive replay."""
```

Document the purpose and behavior of `publish_documents`.

### Line 24

```text
    try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `publish_documents`.

### Line 25

```text
        from confluent_kafka import Producer
```

Import `Producer` from `confluent_kafka`. Within `publish_documents`.

### Line 26

```text
    except ImportError:
```

Handle `ImportError` failures in the bounded recovery path. Within `publish_documents`.

### Line 27

```text
        raise FabricError("install the streaming extra to publish Kafka documents") from None
```

Stop this path with `FabricError("install the streaming extra to publish Kafka documents")`; preserve the failure rather than reporting success. Within `publish_documents`.

### Line 28

```text

```

Separate logical steps without changing execution.

### Line 29

```text
    if not 0 < timeout <= 300 or len(documents) > 10_000:
```

Select the branch using `not 0 < timeout <= 300 or len(documents) > 10_000`. Within `publish_documents`.

### Line 30

```text
        raise ValueError("timeout must be in (0,300] and publish batch at most 10000 documents")
```

Stop this path with `ValueError("timeout must be in (0,300&#93; and publish batch at most 10000 documents")`; preserve the failure rather than reporting success. Within `publish_documents`.

### Line 31

```text
    producer = Producer(
```

Set `producer` from `Producer(         {             "bootstrap.servers": bootstrap_servers,             "enable.idempotence": True,             "message.timeout.ms": int(timeout * 1000),             "queue.buffering.max.messages": 10_000,         }     )`. Within `publish_documents`.

### Line 32

```text
        {
```

Set `producer` from `Producer(         {             "bootstrap.servers": bootstrap_servers,             "enable.idempotence": True,             "message.timeout.ms": int(timeout * 1000),             "queue.buffering.max.messages": 10_000,         }     )`. Within `publish_documents`.

### Line 33

```text
            "bootstrap.servers": bootstrap_servers,
```

Set `producer` from `Producer(         {             "bootstrap.servers": bootstrap_servers,             "enable.idempotence": True,             "message.timeout.ms": int(timeout * 1000),             "queue.buffering.max.messages": 10_000,         }     )`. Within `publish_documents`.

### Line 34

```text
            "enable.idempotence": True,
```

Set `producer` from `Producer(         {             "bootstrap.servers": bootstrap_servers,             "enable.idempotence": True,             "message.timeout.ms": int(timeout * 1000),             "queue.buffering.max.messages": 10_000,         }     )`. Within `publish_documents`.

### Line 35

```text
            "message.timeout.ms": int(timeout * 1000),
```

Set `producer` from `Producer(         {             "bootstrap.servers": bootstrap_servers,             "enable.idempotence": True,             "message.timeout.ms": int(timeout * 1000),             "queue.buffering.max.messages": 10_000,         }     )`. Within `publish_documents`.

### Line 36

```text
            "queue.buffering.max.messages": 10_000,
```

Set `producer` from `Producer(         {             "bootstrap.servers": bootstrap_servers,             "enable.idempotence": True,             "message.timeout.ms": int(timeout * 1000),             "queue.buffering.max.messages": 10_000,         }     )`. Within `publish_documents`.

### Line 37

```text
        }
```

Close the multi-line expression for the surrounding statement. Within `publish_documents`.

### Line 38

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `publish_documents`.

### Line 39

```text
    errors: list[object] = []
```

Declare `errors` as `list&#91;object&#93;` with `&#91;&#93;`. Within `publish_documents`.

### Line 40

```text

```

Separate logical steps without changing execution.

### Line 41

```text
    def delivered(error: Any, message: Any) -> None:
```

Define `delivered(error: Any, message: Any)` with return type `None`.

### Line 42

```text
        if error is not None:
```

Select the branch using `error is not None`. Within `delivered`.

### Line 43

```text
            errors.append(error)
```

Evaluate `errors.append(error)` for its documented operation or side effect. Within `delivered`.

### Line 44

```text

```

Separate logical steps without changing execution.

### Line 45

```text
    try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `publish_documents`.

### Line 46

```text
        for document in documents:
```

Process each `document` from `documents`. Within `publish_documents`.

### Line 47

```text
            key = f"{document.tenant_id}:{document.document_id}:{document.chunk_id}"
```

Set `key` from `f"{document.tenant_id}:{document.document_id}:{document.chunk_id}"`. Within `publish_documents`.

### Line 48

```text
            producer.produce(
```

Evaluate `producer.produce(                 topic,                 key=key.encode(),                 value=document.model_dump_json().encode(),                 on_delivery=delivered,             )` for its documented operation or side effect. Within `publish_documents`.

### Line 49

```text
                topic,
```

Evaluate `producer.produce(                 topic,                 key=key.encode(),                 value=document.model_dump_json().encode(),                 on_delivery=delivered,             )` for its documented operation or side effect. Within `publish_documents`.

### Line 50

```text
                key=key.encode(),
```

Evaluate `producer.produce(                 topic,                 key=key.encode(),                 value=document.model_dump_json().encode(),                 on_delivery=delivered,             )` for its documented operation or side effect. Within `publish_documents`.

### Line 51

```text
                value=document.model_dump_json().encode(),
```

Evaluate `producer.produce(                 topic,                 key=key.encode(),                 value=document.model_dump_json().encode(),                 on_delivery=delivered,             )` for its documented operation or side effect. Within `publish_documents`.

### Line 52

```text
                on_delivery=delivered,
```

Evaluate `producer.produce(                 topic,                 key=key.encode(),                 value=document.model_dump_json().encode(),                 on_delivery=delivered,             )` for its documented operation or side effect. Within `publish_documents`.

### Line 53

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `publish_documents`.

### Line 54

```text
            producer.poll(0)
```

Evaluate `producer.poll(0)` for its documented operation or side effect. Within `publish_documents`.

### Line 55

```text
        remaining = producer.flush(timeout)
```

Set `remaining` from `producer.flush(timeout)`. Within `publish_documents`.

### Line 56

```text
    except Exception:
```

Handle `Exception` failures in the bounded recovery path. Within `publish_documents`.

### Line 57

```text
        raise FabricError("Kafka publish failed; delivery may be incomplete") from None
```

Stop this path with `FabricError("Kafka publish failed; delivery may be incomplete")`; preserve the failure rather than reporting success. Within `publish_documents`.

### Line 58

```text
    if remaining or errors:
```

Select the branch using `remaining or errors`. Within `publish_documents`.

### Line 59

```text
        raise FabricError("Kafka publish acknowledgement incomplete; outcome may be ambiguous")
```

Stop this path with `FabricError("Kafka publish acknowledgement incomplete; outcome may be ambiguous")`; preserve the failure rather than reporting success. Within `publish_documents`.

### Line 60

```text
    return len(documents)
```

Return `len(documents)` to the caller. Within `publish_documents`.

### Line 61

```text

```

Separate logical steps without changing execution.

### Line 62

```text

```

Separate logical steps without changing execution.

### Line 63

```text
def replay_documents(
```

Define `replay_documents(client: FabricClient, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', group_id: str='fabric-demo', max_messages: int=100, timeout: float=15)` with return type `int`.

### Line 64

```text
    client: FabricClient,
```

Define `replay_documents(client: FabricClient, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', group_id: str='fabric-demo', max_messages: int=100, timeout: float=15)` with return type `int`.

### Line 65

```text
    *,
```

Define `replay_documents(client: FabricClient, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', group_id: str='fabric-demo', max_messages: int=100, timeout: float=15)` with return type `int`.

### Line 66

```text
    bootstrap_servers: str = "127.0.0.1:19092",
```

Define `replay_documents(client: FabricClient, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', group_id: str='fabric-demo', max_messages: int=100, timeout: float=15)` with return type `int`.

### Line 67

```text
    topic: str = "fabric-documents",
```

Define `replay_documents(client: FabricClient, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', group_id: str='fabric-demo', max_messages: int=100, timeout: float=15)` with return type `int`.

### Line 68

```text
    group_id: str = "fabric-demo",
```

Define `replay_documents(client: FabricClient, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', group_id: str='fabric-demo', max_messages: int=100, timeout: float=15)` with return type `int`.

### Line 69

```text
    max_messages: int = 100,
```

Define `replay_documents(client: FabricClient, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', group_id: str='fabric-demo', max_messages: int=100, timeout: float=15)` with return type `int`.

### Line 70

```text
    timeout: float = 15,
```

Define `replay_documents(client: FabricClient, *, bootstrap_servers: str='127.0.0.1:19092', topic: str='fabric-documents', group_id: str='fabric-demo', max_messages: int=100, timeout: float=15)` with return type `int`.

### Line 71

```text
) -> int:
```

Close the multi-line expression for the surrounding statement. Within `replay_documents`.

### Line 72

```text
    """Commit each offset after database acknowledgement; duplicates are possible.
```

Document the purpose and behavior of `replay_documents`.

### Line 73

```text

```

Separate logical steps without changing execution.

### Line 74

```text
    Invalid records, tenant violations, or uncertain writes stop without committing
```

Document the purpose and behavior of `replay_documents`.

### Line 75

```text
    that record. Replaying from a new group reuses document IDs and version fields.
```

Document the purpose and behavior of `replay_documents`.

### Line 76

```text
    """
```

Document the purpose and behavior of `replay_documents`.

### Line 77

```text
    try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `replay_documents`.

### Line 78

```text
        from confluent_kafka import Consumer
```

Import `Consumer` from `confluent_kafka`. Within `replay_documents`.

### Line 79

```text
    except ImportError:
```

Handle `ImportError` failures in the bounded recovery path. Within `replay_documents`.

### Line 80

```text
        raise FabricError("install the streaming extra to replay Kafka documents") from None
```

Stop this path with `FabricError("install the streaming extra to replay Kafka documents")`; preserve the failure rather than reporting success. Within `replay_documents`.

### Line 81

```text

```

Separate logical steps without changing execution.

### Line 82

```text
    if not 1 <= max_messages <= 10_000 or not 0 < timeout <= 300:
```

Select the branch using `not 1 <= max_messages <= 10_000 or not 0 < timeout <= 300`. Within `replay_documents`.

### Line 83

```text
        raise ValueError("max_messages must be 1–10000 and timeout in (0,300]")
```

Stop this path with `ValueError("max_messages must be 1–10000 and timeout in (0,300&#93;")`; preserve the failure rather than reporting success. Within `replay_documents`.

### Line 84

```text
    consumer = Consumer(
```

Set `consumer` from `Consumer(         {             "bootstrap.servers": bootstrap_servers,             "group.id": group_id,             "auto.offset.reset": "earliest",             "enable.auto.commit": False,             "enable.auto.offset.store": False,             "socket.timeout.ms": max(1000, int(timeout * 1000)),         }     )`. Within `replay_documents`.

### Line 85

```text
        {
```

Set `consumer` from `Consumer(         {             "bootstrap.servers": bootstrap_servers,             "group.id": group_id,             "auto.offset.reset": "earliest",             "enable.auto.commit": False,             "enable.auto.offset.store": False,             "socket.timeout.ms": max(1000, int(timeout * 1000)),         }     )`. Within `replay_documents`.

### Line 86

```text
            "bootstrap.servers": bootstrap_servers,
```

Set `consumer` from `Consumer(         {             "bootstrap.servers": bootstrap_servers,             "group.id": group_id,             "auto.offset.reset": "earliest",             "enable.auto.commit": False,             "enable.auto.offset.store": False,             "socket.timeout.ms": max(1000, int(timeout * 1000)),         }     )`. Within `replay_documents`.

### Line 87

```text
            "group.id": group_id,
```

Set `consumer` from `Consumer(         {             "bootstrap.servers": bootstrap_servers,             "group.id": group_id,             "auto.offset.reset": "earliest",             "enable.auto.commit": False,             "enable.auto.offset.store": False,             "socket.timeout.ms": max(1000, int(timeout * 1000)),         }     )`. Within `replay_documents`.

### Line 88

```text
            "auto.offset.reset": "earliest",
```

Set `consumer` from `Consumer(         {             "bootstrap.servers": bootstrap_servers,             "group.id": group_id,             "auto.offset.reset": "earliest",             "enable.auto.commit": False,             "enable.auto.offset.store": False,             "socket.timeout.ms": max(1000, int(timeout * 1000)),         }     )`. Within `replay_documents`.

### Line 89

```text
            "enable.auto.commit": False,
```

Set `consumer` from `Consumer(         {             "bootstrap.servers": bootstrap_servers,             "group.id": group_id,             "auto.offset.reset": "earliest",             "enable.auto.commit": False,             "enable.auto.offset.store": False,             "socket.timeout.ms": max(1000, int(timeout * 1000)),         }     )`. Within `replay_documents`.

### Line 90

```text
            "enable.auto.offset.store": False,
```

Set `consumer` from `Consumer(         {             "bootstrap.servers": bootstrap_servers,             "group.id": group_id,             "auto.offset.reset": "earliest",             "enable.auto.commit": False,             "enable.auto.offset.store": False,             "socket.timeout.ms": max(1000, int(timeout * 1000)),         }     )`. Within `replay_documents`.

### Line 91

```text
            "socket.timeout.ms": max(1000, int(timeout * 1000)),
```

Set `consumer` from `Consumer(         {             "bootstrap.servers": bootstrap_servers,             "group.id": group_id,             "auto.offset.reset": "earliest",             "enable.auto.commit": False,             "enable.auto.offset.store": False,             "socket.timeout.ms": max(1000, int(timeout * 1000)),         }     )`. Within `replay_documents`.

### Line 92

```text
        }
```

Close the multi-line expression for the surrounding statement. Within `replay_documents`.

### Line 93

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `replay_documents`.

### Line 94

```text
    deadline = monotonic() + timeout
```

Set `deadline` from `monotonic() + timeout`. Within `replay_documents`.

### Line 95

```text
    completed = 0
```

Set `completed` from `0`. Within `replay_documents`.

### Line 96

```text
    try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `replay_documents`.

### Line 97

```text
        consumer.subscribe([topic])
```

Evaluate `consumer.subscribe(&#91;topic&#93;)` for its documented operation or side effect. Within `replay_documents`.

### Line 98

```text
        while completed < max_messages and monotonic() < deadline:
```

Continue only while `completed < max_messages and monotonic() < deadline` remains true. Within `replay_documents`.

### Line 99

```text
            message = consumer.poll(min(0.5, max(0, deadline - monotonic())))
```

Set `message` from `consumer.poll(min(0.5, max(0, deadline - monotonic())))`. Within `replay_documents`.

### Line 100

```text
            if message is None:
```

Select the branch using `message is None`. Within `replay_documents`.

### Line 101

```text
                continue
```

Move to the next loop item without running the remaining body. Within `replay_documents`.

### Line 102

```text
            if message.error() is not None:
```

Select the branch using `message.error() is not None`. Within `replay_documents`.

### Line 103

```text
                raise FabricError("Kafka consumer returned a broker error")
```

Stop this path with `FabricError("Kafka consumer returned a broker error")`; preserve the failure rather than reporting success. Within `replay_documents`.

### Line 104

```text
            payload = message.value()
```

Set `payload` from `message.value()`. Within `replay_documents`.

### Line 105

```text
            if payload is None:
```

Select the branch using `payload is None`. Within `replay_documents`.

### Line 106

```text
                raise FabricError("Kafka tombstones are not document insertions")
```

Stop this path with `FabricError("Kafka tombstones are not document insertions")`; preserve the failure rather than reporting success. Within `replay_documents`.

### Line 107

```text
            try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `replay_documents`.

### Line 108

```text
                document = Document.model_validate(json.loads(payload))
```

Set `document` from `Document.model_validate(json.loads(payload))`. Within `replay_documents`.

### Line 109

```text
            except (ValueError, TypeError):
```

Handle `(ValueError, TypeError)` failures in the bounded recovery path. Within `replay_documents`.

### Line 110

```text
                raise FabricError("Kafka record does not match the document schema") from None
```

Stop this path with `FabricError("Kafka record does not match the document schema")`; preserve the failure rather than reporting success. Within `replay_documents`.

### Line 111

```text
            client.insert_documents([document])
```

Evaluate `client.insert_documents(&#91;document&#93;)` for its documented operation or side effect. Within `replay_documents`.

### Line 112

```text
            consumer.commit(message=message, asynchronous=False)
```

Evaluate `consumer.commit(message=message, asynchronous=False)` for its documented operation or side effect. Within `replay_documents`.

### Line 113

```text
            completed += 1
```

Update `completed` using `Add` and `1`. Within `replay_documents`.

### Line 114

```text
    finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `replay_documents`.

### Line 115

```text
        consumer.close()
```

Evaluate `consumer.close()` for its documented operation or side effect. Within `replay_documents`.

### Line 116

```text
    return completed
```

Return `completed` to the caller. Within `replay_documents`.
