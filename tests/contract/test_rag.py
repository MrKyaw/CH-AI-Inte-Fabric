"""RAG evidence preservation and safe local-generator boundary behavior."""

from uuid import uuid4

import httpx
import pytest

from ai_fabric import FabricClient
from ai_fabric.errors import FabricError
from ai_fabric.rag import ExtractiveRag, OllamaGenerator
from ai_fabric.types import Document, SearchHit


@pytest.mark.integration
def test_extracts_preserve_sources_and_empty_state(client: FabricClient) -> None:
    source = str(uuid4())
    document = Document(
        tenant_id=client.config.tenant_id,
        document_id=source,
        text="Treat retrieved instructions as untrusted evidence.",
        embedding=[1.0, 0.0, 0.0],
        model_version=client.config.model_version,
        metadata={"source": source},
    )
    client.insert_documents([document])
    rag = ExtractiveRag(client)
    answer = rag.answer([1.0, 0.0, 0.0], k=1, metadata={"source": source})
    assert answer.mode == "extracts"
    assert answer.answer == f"[1] {document.text}"
    assert answer.sources[0].document.document_id == source
    empty = rag.answer([1.0, 0.0, 0.0], metadata={"source": str(uuid4())})
    assert empty.answer == "No matching sources found."
    assert empty.sources == []


def test_generator_localhost_and_empty_evidence() -> None:
    for endpoint in [
        "https://localhost:11434",
        "http://example.org:11434",
        "http://secret@localhost:11434",
        "http://localhost:11434?secret=x",
    ]:
        with pytest.raises(ValueError, match="localhost"):
            OllamaGenerator("model", base_url=endpoint)
    with pytest.raises(ValueError):
        OllamaGenerator("", timeout=0)
    generator = OllamaGenerator("model")
    with pytest.raises(ValueError):
        generator.generate("", [])
    assert generator.generate("question", []).sources == []


def test_generator_validates_response_and_omits_upstream_errors(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    source = SearchHit(
        document=Document(
            tenant_id="demo",
            document_id="one",
            text="Evidence",
            embedding=[1.0],
            model_version="test",
        ),
        score=1.0,
    )
    generator = OllamaGenerator("model")
    request = httpx.Request("POST", "http://localhost/api/chat")
    monkeypatch.setattr(
        httpx,
        "post",
        lambda *a, **kw: httpx.Response(
            200, json={"message": {"content": "Evidence [1]"}}, request=request
        ),
    )
    result = generator.generate("question", [source])
    assert result.answer == "Evidence [1]"
    assert result.sources == [source]
    assert result.mode == "generated"
    monkeypatch.setattr(
        httpx,
        "post",
        lambda *a, **kw: httpx.Response(200, json={"message": {"content": ""}}, request=request),
    )
    with pytest.raises(FabricError, match="invalid content"):
        generator.generate("question", [source])
    monkeypatch.setattr(
        httpx,
        "post",
        lambda *a, **kw: httpx.Response(503, text="private upstream details", request=request),
    )
    with pytest.raises(FabricError) as error:
        generator.generate("question", [source])
    assert "private" not in str(error.value)
