# `tests/integration/test_services.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `b609577a10fa1bebd68a77483512828c8303af02d23bf4449d0a6ad125005181` · 89 source lines.

[Source](../../../../tests/integration/test_services.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Real optional-service checks; run with Compose streaming profile and model cache."""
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
import numpy as np
```

Load dependencies: `numpy`. At module initialization.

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
from ai_fabric import FabricClient, FabricConfig
```

Import `FabricClient, FabricConfig` from `ai_fabric`. At module initialization.

### Line 9

```text
from ai_fabric.embeddings import DIMENSIONS, MODEL_VERSION, LocalEmbedder
```

Import `DIMENSIONS, MODEL_VERSION, LocalEmbedder` from `ai_fabric.embeddings`. At module initialization.

### Line 10

```text
from ai_fabric.rag import ExtractiveRag
```

Import `ExtractiveRag` from `ai_fabric.rag`. At module initialization.

### Line 11

```text
from ai_fabric.streaming import publish_documents, replay_documents
```

Import `publish_documents, replay_documents` from `ai_fabric.streaming`. At module initialization.

### Line 12

```text
from ai_fabric.types import Document
```

Import `Document` from `ai_fabric.types`. At module initialization.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text

```

Separate logical steps without changing execution.

### Line 15

```text
@pytest.mark.services
```

Complete Python expression syntax used by the surrounding operation.

### Line 16

```text
def test_kafka_replay_acknowledges_and_resolves_duplicates(client: FabricClient) -> None:
```

Define `test_kafka_replay_acknowledges_and_resolves_duplicates(client: FabricClient)` with return type `None`.

### Line 17

```text
    topic = f"fabric-test-{uuid4().hex}"
```

Set `topic` from `f"fabric-test-{uuid4().hex}"`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 18

```text
    source = uuid4().hex
```

Set `source` from `uuid4().hex`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 19

```text
    document = Document(
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Kafka replay retains a stable identity.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 20

```text
        tenant_id=client.config.tenant_id,
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Kafka replay retains a stable identity.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 21

```text
        document_id=source,
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Kafka replay retains a stable identity.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 22

```text
        text="Kafka replay retains a stable identity.",
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Kafka replay retains a stable identity.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 23

```text
        embedding=[1.0, 0.0, 0.0],
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Kafka replay retains a stable identity.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 24

```text
        model_version=client.config.model_version,
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Kafka replay retains a stable identity.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 25

```text
        metadata={"source": source},
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Kafka replay retains a stable identity.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 26

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 27

```text
    assert publish_documents([document], topic=topic, timeout=30) == 1
```

Require `publish_documents(&#91;document&#93;, topic=topic, timeout=30) == 1`; a false result fails this assertion. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 28

```text
    last_group = ""
```

Set `last_group` from `""`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 29

```text
    for _ in range(2):
```

Process each `_` from `range(2)`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 30

```text
        last_group = f"replay-{uuid4()}"
```

Set `last_group` from `f"replay-{uuid4()}"`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 31

```text
        assert (
```

Require `replay_documents(client, topic=topic, group_id=last_group, max_messages=1, timeout=30)             == 1`; a false result fails this assertion. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 32

```text
            replay_documents(client, topic=topic, group_id=last_group, max_messages=1, timeout=30)
```

Require `replay_documents(client, topic=topic, group_id=last_group, max_messages=1, timeout=30)             == 1`; a false result fails this assertion. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 33

```text
            == 1
```

Require `replay_documents(client, topic=topic, group_id=last_group, max_messages=1, timeout=30)             == 1`; a false result fails this assertion. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 34

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 35

```text
    hits = client.search_vectors([1.0, 0.0, 0.0], k=10, metadata={"source": source})
```

Set `hits` from `client.search_vectors(&#91;1.0, 0.0, 0.0&#93;, k=10, metadata={"source": source})`. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 36

```text
    assert len(hits) == 1
```

Require `len(hits) == 1`; a false result fails this assertion. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 37

```text
    assert hits[0].document.document_id == source
```

Require `hits&#91;0&#93;.document.document_id == source`; a false result fails this assertion. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 38

```text
    assert (
```

Require `replay_documents(client, topic=topic, group_id=last_group, max_messages=1, timeout=3) == 0`; a false result fails this assertion. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 39

```text
        replay_documents(client, topic=topic, group_id=last_group, max_messages=1, timeout=3) == 0
```

Require `replay_documents(client, topic=topic, group_id=last_group, max_messages=1, timeout=3) == 0`; a false result fails this assertion. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 40

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_kafka_replay_acknowledges_and_resolves_duplicates`.

### Line 41

```text

```

Separate logical steps without changing execution.

### Line 42

```text

```

Separate logical steps without changing execution.

### Line 43

```text
@pytest.mark.model
```

Complete Python expression syntax used by the surrounding operation.

### Line 44

```text
def test_real_local_embeddings_and_rag(client: FabricClient) -> None:
```

Define `test_real_local_embeddings_and_rag(client: FabricClient)` with return type `None`.

### Line 45

```text
    embedder = LocalEmbedder()
```

Set `embedder` from `LocalEmbedder()`. Within `test_real_local_embeddings_and_rag`.

### Line 46

```text
    texts = [
```

Set `texts` from `&#91;         "Historical feature joins prevent future data leakage "         "using event and availability cutoffs.",         "Kafka sends messages between producers and consumers through topics.",         "Vectors rank document embeddings by cosine similarity.",     &#93;`. Within `test_real_local_embeddings_and_rag`.

### Line 47

```text
        "Historical feature joins prevent future data leakage "
```

Set `texts` from `&#91;         "Historical feature joins prevent future data leakage "         "using event and availability cutoffs.",         "Kafka sends messages between producers and consumers through topics.",         "Vectors rank document embeddings by cosine similarity.",     &#93;`. Within `test_real_local_embeddings_and_rag`.

### Line 48

```text
        "using event and availability cutoffs.",
```

Set `texts` from `&#91;         "Historical feature joins prevent future data leakage "         "using event and availability cutoffs.",         "Kafka sends messages between producers and consumers through topics.",         "Vectors rank document embeddings by cosine similarity.",     &#93;`. Within `test_real_local_embeddings_and_rag`.

### Line 49

```text
        "Kafka sends messages between producers and consumers through topics.",
```

Set `texts` from `&#91;         "Historical feature joins prevent future data leakage "         "using event and availability cutoffs.",         "Kafka sends messages between producers and consumers through topics.",         "Vectors rank document embeddings by cosine similarity.",     &#93;`. Within `test_real_local_embeddings_and_rag`.

### Line 50

```text
        "Vectors rank document embeddings by cosine similarity.",
```

Set `texts` from `&#91;         "Historical feature joins prevent future data leakage "         "using event and availability cutoffs.",         "Kafka sends messages between producers and consumers through topics.",         "Vectors rank document embeddings by cosine similarity.",     &#93;`. Within `test_real_local_embeddings_and_rag`.

### Line 51

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `test_real_local_embeddings_and_rag`.

### Line 52

```text
    query = "How do point in time feature joins avoid future information?"
```

Set `query` from `"How do point in time feature joins avoid future information?"`. Within `test_real_local_embeddings_and_rag`.

### Line 53

```text
    vectors = embedder.embed([*texts, query])
```

Set `vectors` from `embedder.embed(&#91;*texts, query&#93;)`. Within `test_real_local_embeddings_and_rag`.

### Line 54

```text
    assert np.asarray(vectors).shape == (4, DIMENSIONS)
```

Require `np.asarray(vectors).shape == (4, DIMENSIONS)`; a false result fails this assertion. Within `test_real_local_embeddings_and_rag`.

### Line 55

```text
    assert np.isfinite(vectors).all()
```

Require `np.isfinite(vectors).all()`; a false result fails this assertion. Within `test_real_local_embeddings_and_rag`.

### Line 56

```text
    assert embedder.embed([]) == []
```

Require `embedder.embed(&#91;&#93;) == &#91;&#93;`; a false result fails this assertion. Within `test_real_local_embeddings_and_rag`.

### Line 57

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_real_local_embeddings_and_rag`.

### Line 58

```text
        embedder.embed([""])
```

Evaluate `embedder.embed(&#91;""&#93;)` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 59

```text
    config = client.config.model_copy(
```

Set `config` from `client.config.model_copy(         update={"dimensions": DIMENSIONS, "model_version": MODEL_VERSION}     )`. Within `test_real_local_embeddings_and_rag`.

### Line 60

```text
        update={"dimensions": DIMENSIONS, "model_version": MODEL_VERSION}
```

Set `config` from `client.config.model_copy(         update={"dimensions": DIMENSIONS, "model_version": MODEL_VERSION}     )`. Within `test_real_local_embeddings_and_rag`.

### Line 61

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_real_local_embeddings_and_rag`.

### Line 62

```text
    source = str(uuid4())
```

Set `source` from `str(uuid4())`. Within `test_real_local_embeddings_and_rag`.

### Line 63

```text
    with FabricClient(FabricConfig.model_validate(config.model_dump())) as model_client:
```

Enter resource context `FabricClient(FabricConfig.model_validate(config.model_dump()))` and run its cleanup on exit. Within `test_real_local_embeddings_and_rag`.

### Line 64

```text
        model_client.insert_documents(
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 65

```text
            [
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 66

```text
                Document(
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 67

```text
                    tenant_id=config.tenant_id,
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 68

```text
                    document_id=f"{source}-{index}",
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 69

```text
                    text=text,
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 70

```text
                    embedding=vector,
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 71

```text
                    model_version=MODEL_VERSION,
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 72

```text
                    metadata={"source": source},
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 73

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `test_real_local_embeddings_and_rag`.

### Line 74

```text
                for index, (text, vector) in enumerate(zip(texts, vectors[:3], strict=True))
```

Evaluate `model_client.insert_documents(             &#91;                 Document(                     tenant_id=config.tenant_id,                     document_id=f"{source}-{index}",                     text=text,                     embedding=vector,                     model_version=MODEL_VERSION,                     metadata={"source": source},                 )                 for index, (text, vector) in enumerate(zip(texts, vectors&#91;:3&#93;, strict=True))             &#93;         )` for its documented operation or side effect. Within `test_real_local_embeddings_and_rag`.

### Line 75

```text
            ]
```

Close the multi-line expression for the surrounding statement. Within `test_real_local_embeddings_and_rag`.

### Line 76

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_real_local_embeddings_and_rag`.

### Line 77

```text
        result = ExtractiveRag(model_client).answer(vectors[-1], k=1, metadata={"source": source})
```

Set `result` from `ExtractiveRag(model_client).answer(vectors&#91;-1&#93;, k=1, metadata={"source": source})`. Within `test_real_local_embeddings_and_rag`.

### Line 78

```text
        assert result.sources[0].document.text == texts[0]
```

Require `result.sources&#91;0&#93;.document.text == texts&#91;0&#93;`; a false result fails this assertion. Within `test_real_local_embeddings_and_rag`.

### Line 79

```text
        assert result.answer.startswith("[1]")
```

Require `result.answer.startswith("&#91;1&#93;")`; a false result fails this assertion. Within `test_real_local_embeddings_and_rag`.

### Line 80

```text
        offline = LocalEmbedder(offline=True)
```

Set `offline` from `LocalEmbedder(offline=True)`. Within `test_real_local_embeddings_and_rag`.

### Line 81

```text
        # Quantized ONNX inference depends on padding shape; reproduce the same batch.
```

Record the implementation rationale or boundary: Quantized ONNX inference depends on padding shape; reproduce the same batch.

### Line 82

```text
        assert np.asarray(offline.embed([*texts, query])) == pytest.approx(
```

Require `np.asarray(offline.embed(&#91;*texts, query&#93;)) == pytest.approx(             np.asarray(vectors), abs=1e-6         )`; a false result fails this assertion. Within `test_real_local_embeddings_and_rag`.

### Line 83

```text
            np.asarray(vectors), abs=1e-6
```

Require `np.asarray(offline.embed(&#91;*texts, query&#93;)) == pytest.approx(             np.asarray(vectors), abs=1e-6         )`; a false result fails this assertion. Within `test_real_local_embeddings_and_rag`.

### Line 84

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_real_local_embeddings_and_rag`.

### Line 85

```text
        # A separately embedded user query must still retrieve the expected source.
```

Record the implementation rationale or boundary: A separately embedded user query must still retrieve the expected source.

### Line 86

```text
        separate = ExtractiveRag(model_client).answer(
```

Set `separate` from `ExtractiveRag(model_client).answer(             offline.embed(&#91;query&#93;)&#91;0&#93;, k=1, metadata={"source": source}         )`. Within `test_real_local_embeddings_and_rag`.

### Line 87

```text
            offline.embed([query])[0], k=1, metadata={"source": source}
```

Set `separate` from `ExtractiveRag(model_client).answer(             offline.embed(&#91;query&#93;)&#91;0&#93;, k=1, metadata={"source": source}         )`. Within `test_real_local_embeddings_and_rag`.

### Line 88

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_real_local_embeddings_and_rag`.

### Line 89

```text
        assert separate.sources[0].document.text == texts[0]
```

Require `separate.sources&#91;0&#93;.document.text == texts&#91;0&#93;`; a false result fails this assertion. Within `test_real_local_embeddings_and_rag`.
