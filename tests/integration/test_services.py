"""Real optional-service checks; run with Compose streaming profile and model cache."""

from uuid import uuid4

import numpy as np
import pytest

from ai_fabric import FabricClient, FabricConfig
from ai_fabric.embeddings import DIMENSIONS, MODEL_VERSION, LocalEmbedder
from ai_fabric.rag import ExtractiveRag
from ai_fabric.streaming import publish_documents, replay_documents
from ai_fabric.types import Document


@pytest.mark.services
def test_kafka_replay_acknowledges_and_resolves_duplicates(client: FabricClient) -> None:
    topic = f"fabric-test-{uuid4().hex}"
    source = uuid4().hex
    document = Document(
        tenant_id=client.config.tenant_id,
        document_id=source,
        text="Kafka replay retains a stable identity.",
        embedding=[1.0, 0.0, 0.0],
        model_version=client.config.model_version,
        metadata={"source": source},
    )
    assert publish_documents([document], topic=topic, timeout=30) == 1
    last_group = ""
    for _ in range(2):
        last_group = f"replay-{uuid4()}"
        assert (
            replay_documents(client, topic=topic, group_id=last_group, max_messages=1, timeout=30)
            == 1
        )
    hits = client.search_vectors([1.0, 0.0, 0.0], k=10, metadata={"source": source})
    assert len(hits) == 1
    assert hits[0].document.document_id == source
    assert (
        replay_documents(client, topic=topic, group_id=last_group, max_messages=1, timeout=3) == 0
    )


@pytest.mark.model
def test_real_local_embeddings_and_rag(client: FabricClient) -> None:
    embedder = LocalEmbedder()
    texts = [
        "Historical feature joins prevent future data leakage "
        "using event and availability cutoffs.",
        "Kafka sends messages between producers and consumers through topics.",
        "Vectors rank document embeddings by cosine similarity.",
    ]
    query = "How do point in time feature joins avoid future information?"
    vectors = embedder.embed([*texts, query])
    assert np.asarray(vectors).shape == (4, DIMENSIONS)
    assert np.isfinite(vectors).all()
    assert embedder.embed([]) == []
    with pytest.raises(ValueError):
        embedder.embed([""])
    config = client.config.model_copy(
        update={"dimensions": DIMENSIONS, "model_version": MODEL_VERSION}
    )
    source = str(uuid4())
    with FabricClient(FabricConfig.model_validate(config.model_dump())) as model_client:
        model_client.insert_documents(
            [
                Document(
                    tenant_id=config.tenant_id,
                    document_id=f"{source}-{index}",
                    text=text,
                    embedding=vector,
                    model_version=MODEL_VERSION,
                    metadata={"source": source},
                )
                for index, (text, vector) in enumerate(zip(texts, vectors[:3], strict=True))
            ]
        )
        result = ExtractiveRag(model_client).answer(vectors[-1], k=1, metadata={"source": source})
        assert result.sources[0].document.text == texts[0]
        assert result.answer.startswith("[1]")
        offline = LocalEmbedder(offline=True)
        # Quantized ONNX inference depends on padding shape; reproduce the same batch.
        assert np.asarray(offline.embed([*texts, query])) == pytest.approx(
            np.asarray(vectors), abs=1e-6
        )
        # A separately embedded user query must still retrieve the expected source.
        separate = ExtractiveRag(model_client).answer(
            offline.embed([query])[0], k=1, metadata={"source": source}
        )
        assert separate.sources[0].document.text == texts[0]
