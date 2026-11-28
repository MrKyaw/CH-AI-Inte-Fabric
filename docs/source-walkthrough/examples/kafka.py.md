# `examples/kafka.py`

Generated; edit the source or generator, then regenerate.

Purpose: broker delivery and replay boundaries.

SHA-256: `549cc0038430292dc89eb72a884dc53179efb0325f052272cc42bf05627d219b` · 32 source lines.

[Source](../../../examples/kafka.py) · [Walkthrough index](../index.md)

### Line 1

```text
"""Publish and consume a document through a local Kafka-compatible broker."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from uuid import uuid4
```

Import `uuid4` from `uuid`. At module initialization.

### Line 4

```text

```

Separate logical steps without changing execution.

### Line 5

```text
from ai_fabric import FabricClient, FabricConfig
```

Import `FabricClient, FabricConfig` from `ai_fabric`. At module initialization.

### Line 6

```text
from ai_fabric.streaming import publish_documents, replay_documents
```

Import `publish_documents, replay_documents` from `ai_fabric.streaming`. At module initialization.

### Line 7

```text
from ai_fabric.types import Document
```

Import `Document` from `ai_fabric.types`. At module initialization.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text

```

Separate logical steps without changing execution.

### Line 10

```text
def main() -> None:
```

Define `main()` with return type `None`.

### Line 11

```text
    config = FabricConfig.from_env()
```

Set `config` from `FabricConfig.from_env()`. Within `main`.

### Line 12

```text
    document = Document(
```

Set `document` from `Document(         tenant_id=config.tenant_id,         document_id="stream-example",         text="A stable identifier survives Kafka replay.",         embedding=&#91;1.0&#93; + &#91;0.0&#93; * (config.dimensions - 1),         model_version=config.model_version,     )`. Within `main`.

### Line 13

```text
        tenant_id=config.tenant_id,
```

Set `document` from `Document(         tenant_id=config.tenant_id,         document_id="stream-example",         text="A stable identifier survives Kafka replay.",         embedding=&#91;1.0&#93; + &#91;0.0&#93; * (config.dimensions - 1),         model_version=config.model_version,     )`. Within `main`.

### Line 14

```text
        document_id="stream-example",
```

Set `document` from `Document(         tenant_id=config.tenant_id,         document_id="stream-example",         text="A stable identifier survives Kafka replay.",         embedding=&#91;1.0&#93; + &#91;0.0&#93; * (config.dimensions - 1),         model_version=config.model_version,     )`. Within `main`.

### Line 15

```text
        text="A stable identifier survives Kafka replay.",
```

Set `document` from `Document(         tenant_id=config.tenant_id,         document_id="stream-example",         text="A stable identifier survives Kafka replay.",         embedding=&#91;1.0&#93; + &#91;0.0&#93; * (config.dimensions - 1),         model_version=config.model_version,     )`. Within `main`.

### Line 16

```text
        embedding=[1.0] + [0.0] * (config.dimensions - 1),
```

Set `document` from `Document(         tenant_id=config.tenant_id,         document_id="stream-example",         text="A stable identifier survives Kafka replay.",         embedding=&#91;1.0&#93; + &#91;0.0&#93; * (config.dimensions - 1),         model_version=config.model_version,     )`. Within `main`.

### Line 17

```text
        model_version=config.model_version,
```

Set `document` from `Document(         tenant_id=config.tenant_id,         document_id="stream-example",         text="A stable identifier survives Kafka replay.",         embedding=&#91;1.0&#93; + &#91;0.0&#93; * (config.dimensions - 1),         model_version=config.model_version,     )`. Within `main`.

### Line 18

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 19

```text
    topic = "fabric-documents"
```

Set `topic` from `"fabric-documents"`. Within `main`.

### Line 20

```text
    print({"published": publish_documents([document], topic=topic)})
```

Evaluate `print({"published": publish_documents(&#91;document&#93;, topic=topic)})` for its documented operation or side effect. Within `main`.

### Line 21

```text
    with FabricClient(config) as client:
```

Enter resource context `FabricClient(config)` and run its cleanup on exit. Within `main`.

### Line 22

```text
        count = replay_documents(
```

Set `count` from `replay_documents(             client, topic=topic, group_id=f"fabric-demo-{uuid4()}", max_messages=1         )`. Within `main`.

### Line 23

```text
            client, topic=topic, group_id=f"fabric-demo-{uuid4()}", max_messages=1
```

Set `count` from `replay_documents(             client, topic=topic, group_id=f"fabric-demo-{uuid4()}", max_messages=1         )`. Within `main`.

### Line 24

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 25

```text
        print({"consumed": count})
```

Evaluate `print({"consumed": count})` for its documented operation or side effect. Within `main`.

### Line 26

```text
        print(
```

Evaluate `print(             &#91;hit.model_dump(mode="json") for hit in client.search_vectors(document.embedding, k=1)&#93;         )` for its documented operation or side effect. Within `main`.

### Line 27

```text
            [hit.model_dump(mode="json") for hit in client.search_vectors(document.embedding, k=1)]
```

Evaluate `print(             &#91;hit.model_dump(mode="json") for hit in client.search_vectors(document.embedding, k=1)&#93;         )` for its documented operation or side effect. Within `main`.

### Line 28

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `main`.

### Line 29

```text

```

Separate logical steps without changing execution.

### Line 30

```text

```

Separate logical steps without changing execution.

### Line 31

```text
if __name__ == "__main__":
```

Select the branch using `__name__ == "__main__"`. At module initialization.

### Line 32

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. At module initialization.
