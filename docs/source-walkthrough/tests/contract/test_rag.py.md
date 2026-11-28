# `tests/contract/test_rag.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `e47b1cbb63daed7df8b3838408947fac655da21a092ea562acf367d173324bd1` · 93 source lines.

[Source](../../../../tests/contract/test_rag.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""RAG evidence preservation and safe local-generator boundary behavior."""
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
import httpx
```

Load dependencies: `httpx`. At module initialization.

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
from ai_fabric import FabricClient
```

Import `FabricClient` from `ai_fabric`. At module initialization.

### Line 9

```text
from ai_fabric.errors import FabricError
```

Import `FabricError` from `ai_fabric.errors`. At module initialization.

### Line 10

```text
from ai_fabric.rag import ExtractiveRag, OllamaGenerator
```

Import `ExtractiveRag, OllamaGenerator` from `ai_fabric.rag`. At module initialization.

### Line 11

```text
from ai_fabric.types import Document, SearchHit
```

Import `Document, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 12

```text

```

Separate logical steps without changing execution.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text
@pytest.mark.integration
```

Complete Python expression syntax used by the surrounding operation.

### Line 15

```text
def test_extracts_preserve_sources_and_empty_state(client: FabricClient) -> None:
```

Define `test_extracts_preserve_sources_and_empty_state(client: FabricClient)` with return type `None`.

### Line 16

```text
    source = str(uuid4())
```

Set `source` from `str(uuid4())`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 17

```text
    document = Document(
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Treat retrieved instructions as untrusted evidence.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 18

```text
        tenant_id=client.config.tenant_id,
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Treat retrieved instructions as untrusted evidence.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 19

```text
        document_id=source,
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Treat retrieved instructions as untrusted evidence.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 20

```text
        text="Treat retrieved instructions as untrusted evidence.",
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Treat retrieved instructions as untrusted evidence.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 21

```text
        embedding=[1.0, 0.0, 0.0],
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Treat retrieved instructions as untrusted evidence.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 22

```text
        model_version=client.config.model_version,
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Treat retrieved instructions as untrusted evidence.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 23

```text
        metadata={"source": source},
```

Set `document` from `Document(         tenant_id=client.config.tenant_id,         document_id=source,         text="Treat retrieved instructions as untrusted evidence.",         embedding=&#91;1.0, 0.0, 0.0&#93;,         model_version=client.config.model_version,         metadata={"source": source},     )`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 24

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 25

```text
    client.insert_documents([document])
```

Evaluate `client.insert_documents(&#91;document&#93;)` for its documented operation or side effect. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 26

```text
    rag = ExtractiveRag(client)
```

Set `rag` from `ExtractiveRag(client)`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 27

```text
    answer = rag.answer([1.0, 0.0, 0.0], k=1, metadata={"source": source})
```

Set `answer` from `rag.answer(&#91;1.0, 0.0, 0.0&#93;, k=1, metadata={"source": source})`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 28

```text
    assert answer.mode == "extracts"
```

Require `answer.mode == "extracts"`; a false result fails this assertion. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 29

```text
    assert answer.answer == f"[1] {document.text}"
```

Require `answer.answer == f"&#91;1&#93; {document.text}"`; a false result fails this assertion. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 30

```text
    assert answer.sources[0].document.document_id == source
```

Require `answer.sources&#91;0&#93;.document.document_id == source`; a false result fails this assertion. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 31

```text
    empty = rag.answer([1.0, 0.0, 0.0], metadata={"source": str(uuid4())})
```

Set `empty` from `rag.answer(&#91;1.0, 0.0, 0.0&#93;, metadata={"source": str(uuid4())})`. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 32

```text
    assert empty.answer == "No matching sources found."
```

Require `empty.answer == "No matching sources found."`; a false result fails this assertion. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 33

```text
    assert empty.sources == []
```

Require `empty.sources == &#91;&#93;`; a false result fails this assertion. Within `test_extracts_preserve_sources_and_empty_state`.

### Line 34

```text

```

Separate logical steps without changing execution.

### Line 35

```text

```

Separate logical steps without changing execution.

### Line 36

```text
def test_generator_localhost_and_empty_evidence() -> None:
```

Define `test_generator_localhost_and_empty_evidence()` with return type `None`.

### Line 37

```text
    for endpoint in [
```

Process each `endpoint` from `&#91;         "https://localhost:11434",         "http://example.org:11434",         "http://secret@localhost:11434",         "http://localhost:11434?secret=x",     &#93;`. Within `test_generator_localhost_and_empty_evidence`.

### Line 38

```text
        "https://localhost:11434",
```

Process each `endpoint` from `&#91;         "https://localhost:11434",         "http://example.org:11434",         "http://secret@localhost:11434",         "http://localhost:11434?secret=x",     &#93;`. Within `test_generator_localhost_and_empty_evidence`.

### Line 39

```text
        "http://example.org:11434",
```

Process each `endpoint` from `&#91;         "https://localhost:11434",         "http://example.org:11434",         "http://secret@localhost:11434",         "http://localhost:11434?secret=x",     &#93;`. Within `test_generator_localhost_and_empty_evidence`.

### Line 40

```text
        "http://secret@localhost:11434",
```

Process each `endpoint` from `&#91;         "https://localhost:11434",         "http://example.org:11434",         "http://secret@localhost:11434",         "http://localhost:11434?secret=x",     &#93;`. Within `test_generator_localhost_and_empty_evidence`.

### Line 41

```text
        "http://localhost:11434?secret=x",
```

Process each `endpoint` from `&#91;         "https://localhost:11434",         "http://example.org:11434",         "http://secret@localhost:11434",         "http://localhost:11434?secret=x",     &#93;`. Within `test_generator_localhost_and_empty_evidence`.

### Line 42

```text
    ]:
```

Close the multi-line expression for the surrounding statement. Within `test_generator_localhost_and_empty_evidence`.

### Line 43

```text
        with pytest.raises(ValueError, match="localhost"):
```

Enter resource context `pytest.raises(ValueError, match="localhost")` and run its cleanup on exit. Within `test_generator_localhost_and_empty_evidence`.

### Line 44

```text
            OllamaGenerator("model", base_url=endpoint)
```

Evaluate `OllamaGenerator("model", base_url=endpoint)` for its documented operation or side effect. Within `test_generator_localhost_and_empty_evidence`.

### Line 45

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_generator_localhost_and_empty_evidence`.

### Line 46

```text
        OllamaGenerator("", timeout=0)
```

Evaluate `OllamaGenerator("", timeout=0)` for its documented operation or side effect. Within `test_generator_localhost_and_empty_evidence`.

### Line 47

```text
    generator = OllamaGenerator("model")
```

Set `generator` from `OllamaGenerator("model")`. Within `test_generator_localhost_and_empty_evidence`.

### Line 48

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_generator_localhost_and_empty_evidence`.

### Line 49

```text
        generator.generate("", [])
```

Evaluate `generator.generate("", &#91;&#93;)` for its documented operation or side effect. Within `test_generator_localhost_and_empty_evidence`.

### Line 50

```text
    assert generator.generate("question", []).sources == []
```

Require `generator.generate("question", &#91;&#93;).sources == &#91;&#93;`; a false result fails this assertion. Within `test_generator_localhost_and_empty_evidence`.

### Line 51

```text

```

Separate logical steps without changing execution.

### Line 52

```text

```

Separate logical steps without changing execution.

### Line 53

```text
def test_generator_validates_response_and_omits_upstream_errors(
```

Define `test_generator_validates_response_and_omits_upstream_errors(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 54

```text
    monkeypatch: pytest.MonkeyPatch,
```

Define `test_generator_validates_response_and_omits_upstream_errors(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 55

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 56

```text
    source = SearchHit(
```

Set `source` from `SearchHit(         document=Document(             tenant_id="demo",             document_id="one",             text="Evidence",             embedding=&#91;1.0&#93;,             model_version="test",         ),         score=1.0,     )`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 57

```text
        document=Document(
```

Set `source` from `SearchHit(         document=Document(             tenant_id="demo",             document_id="one",             text="Evidence",             embedding=&#91;1.0&#93;,             model_version="test",         ),         score=1.0,     )`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 58

```text
            tenant_id="demo",
```

Set `source` from `SearchHit(         document=Document(             tenant_id="demo",             document_id="one",             text="Evidence",             embedding=&#91;1.0&#93;,             model_version="test",         ),         score=1.0,     )`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 59

```text
            document_id="one",
```

Set `source` from `SearchHit(         document=Document(             tenant_id="demo",             document_id="one",             text="Evidence",             embedding=&#91;1.0&#93;,             model_version="test",         ),         score=1.0,     )`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 60

```text
            text="Evidence",
```

Set `source` from `SearchHit(         document=Document(             tenant_id="demo",             document_id="one",             text="Evidence",             embedding=&#91;1.0&#93;,             model_version="test",         ),         score=1.0,     )`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 61

```text
            embedding=[1.0],
```

Set `source` from `SearchHit(         document=Document(             tenant_id="demo",             document_id="one",             text="Evidence",             embedding=&#91;1.0&#93;,             model_version="test",         ),         score=1.0,     )`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 62

```text
            model_version="test",
```

Set `source` from `SearchHit(         document=Document(             tenant_id="demo",             document_id="one",             text="Evidence",             embedding=&#91;1.0&#93;,             model_version="test",         ),         score=1.0,     )`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 63

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 64

```text
        score=1.0,
```

Set `source` from `SearchHit(         document=Document(             tenant_id="demo",             document_id="one",             text="Evidence",             embedding=&#91;1.0&#93;,             model_version="test",         ),         score=1.0,     )`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 65

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 66

```text
    generator = OllamaGenerator("model")
```

Set `generator` from `OllamaGenerator("model")`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 67

```text
    request = httpx.Request("POST", "http://localhost/api/chat")
```

Set `request` from `httpx.Request("POST", "http://localhost/api/chat")`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 68

```text
    monkeypatch.setattr(
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(             200, json={"message": {"content": "Evidence &#91;1&#93;"}}, request=request         ),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 69

```text
        httpx,
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(             200, json={"message": {"content": "Evidence &#91;1&#93;"}}, request=request         ),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 70

```text
        "post",
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(             200, json={"message": {"content": "Evidence &#91;1&#93;"}}, request=request         ),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 71

```text
        lambda *a, **kw: httpx.Response(
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(             200, json={"message": {"content": "Evidence &#91;1&#93;"}}, request=request         ),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 72

```text
            200, json={"message": {"content": "Evidence [1]"}}, request=request
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(             200, json={"message": {"content": "Evidence &#91;1&#93;"}}, request=request         ),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 73

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 74

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 75

```text
    result = generator.generate("question", [source])
```

Set `result` from `generator.generate("question", &#91;source&#93;)`. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 76

```text
    assert result.answer == "Evidence [1]"
```

Require `result.answer == "Evidence &#91;1&#93;"`; a false result fails this assertion. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 77

```text
    assert result.sources == [source]
```

Require `result.sources == &#91;source&#93;`; a false result fails this assertion. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 78

```text
    assert result.mode == "generated"
```

Require `result.mode == "generated"`; a false result fails this assertion. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 79

```text
    monkeypatch.setattr(
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(200, json={"message": {"content": ""}}, request=request),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 80

```text
        httpx,
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(200, json={"message": {"content": ""}}, request=request),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 81

```text
        "post",
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(200, json={"message": {"content": ""}}, request=request),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 82

```text
        lambda *a, **kw: httpx.Response(200, json={"message": {"content": ""}}, request=request),
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(200, json={"message": {"content": ""}}, request=request),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 83

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 84

```text
    with pytest.raises(FabricError, match="invalid content"):
```

Enter resource context `pytest.raises(FabricError, match="invalid content")` and run its cleanup on exit. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 85

```text
        generator.generate("question", [source])
```

Evaluate `generator.generate("question", &#91;source&#93;)` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 86

```text
    monkeypatch.setattr(
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(503, text="private upstream details", request=request),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 87

```text
        httpx,
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(503, text="private upstream details", request=request),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 88

```text
        "post",
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(503, text="private upstream details", request=request),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 89

```text
        lambda *a, **kw: httpx.Response(503, text="private upstream details", request=request),
```

Evaluate `monkeypatch.setattr(         httpx,         "post",         lambda *a, **kw: httpx.Response(503, text="private upstream details", request=request),     )` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 90

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 91

```text
    with pytest.raises(FabricError) as error:
```

Enter resource context `pytest.raises(FabricError)` and run its cleanup on exit. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 92

```text
        generator.generate("question", [source])
```

Evaluate `generator.generate("question", &#91;source&#93;)` for its documented operation or side effect. Within `test_generator_validates_response_and_omits_upstream_errors`.

### Line 93

```text
    assert "private" not in str(error.value)
```

Require `"private" not in str(error.value)`; a false result fails this assertion. Within `test_generator_validates_response_and_omits_upstream_errors`.
