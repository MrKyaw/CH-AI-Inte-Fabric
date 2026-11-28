# `tests/integration/test_api.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `a23679836ae4c292b21e2179804d8a54625e4f812f42bdff99fbe97a884888ed` · 150 source lines.

[Source](../../../../tests/integration/test_api.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""HTTP and CLI acceptance journeys run against the real isolated database fixture."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import json
```

Load dependencies: `json`. At module initialization.

### Line 4

```text
import sys
```

Load dependencies: `sys`. At module initialization.

### Line 5

```text
from datetime import UTC, datetime
```

Import `UTC, datetime` from `datetime`. At module initialization.

### Line 6

```text
from pathlib import Path
```

Import `Path` from `pathlib`. At module initialization.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text
import pytest
```

Load dependencies: `pytest`. At module initialization.

### Line 9

```text
from fastapi.testclient import TestClient
```

Import `TestClient` from `fastapi.testclient`. At module initialization.

### Line 10

```text

```

Separate logical steps without changing execution.

### Line 11

```text
from ai_fabric import Document, FabricClient
```

Import `Document, FabricClient` from `ai_fabric`. At module initialization.

### Line 12

```text
from ai_fabric.api import create_app
```

Import `create_app` from `ai_fabric.api`. At module initialization.

### Line 13

```text
from ai_fabric.cli import main
```

Import `main` from `ai_fabric.cli`. At module initialization.

### Line 14

```text

```

Separate logical steps without changing execution.

### Line 15

```text
pytestmark = pytest.mark.integration
```

Set `pytestmark` from `pytest.mark.integration`. At module initialization.

### Line 16

```text
TOKEN = "synthetic-test-token-12345"
```

Set `TOKEN` from `"synthetic-test-token-12345"`. At module initialization.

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
def test_http_ingest_search_rag_features_and_authorization(client: FabricClient) -> None:
```

Define `test_http_ingest_search_rag_features_and_authorization(client: FabricClient)` with return type `None`.

### Line 20

```text
    app = create_app(
```

Set `app` from `create_app(         client.config, tokens={TOKEN: client.config.tenant_id, TOKEN + "other": "other"}     )`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 21

```text
        client.config, tokens={TOKEN: client.config.tenant_id, TOKEN + "other": "other"}
```

Set `app` from `create_app(         client.config, tokens={TOKEN: client.config.tenant_id, TOKEN + "other": "other"}     )`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 22

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 23

```text
    headers = {"Authorization": "Bearer " + TOKEN}
```

Set `headers` from `{"Authorization": "Bearer " + TOKEN}`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 24

```text
    with TestClient(app) as http:
```

Enter resource context `TestClient(app)` and run its cleanup on exit. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 25

```text
        assert http.get("/health").json() == {"status": "ok"}
```

Require `http.get("/health").json() == {"status": "ok"}`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 26

```text
        assert http.get("/ready").status_code == 401
```

Require `http.get("/ready").status_code == 401`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 27

```text
        assert http.get("/ready", headers=headers).status_code == 200
```

Require `http.get("/ready", headers=headers).status_code == 200`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 28

```text
        assert http.get("/openapi.json").status_code == 200
```

Require `http.get("/openapi.json").status_code == 200`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 29

```text
        doc = Document(
```

Set `doc` from `Document(             tenant_id=client.config.tenant_id,             document_id="api",             text="Cited source",             embedding=&#91;1, 0, 0&#93;,             model_version="test",         ).model_dump(mode="json")`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 30

```text
            tenant_id=client.config.tenant_id,
```

Set `doc` from `Document(             tenant_id=client.config.tenant_id,             document_id="api",             text="Cited source",             embedding=&#91;1, 0, 0&#93;,             model_version="test",         ).model_dump(mode="json")`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 31

```text
            document_id="api",
```

Set `doc` from `Document(             tenant_id=client.config.tenant_id,             document_id="api",             text="Cited source",             embedding=&#91;1, 0, 0&#93;,             model_version="test",         ).model_dump(mode="json")`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 32

```text
            text="Cited source",
```

Set `doc` from `Document(             tenant_id=client.config.tenant_id,             document_id="api",             text="Cited source",             embedding=&#91;1, 0, 0&#93;,             model_version="test",         ).model_dump(mode="json")`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 33

```text
            embedding=[1, 0, 0],
```

Set `doc` from `Document(             tenant_id=client.config.tenant_id,             document_id="api",             text="Cited source",             embedding=&#91;1, 0, 0&#93;,             model_version="test",         ).model_dump(mode="json")`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 34

```text
            model_version="test",
```

Set `doc` from `Document(             tenant_id=client.config.tenant_id,             document_id="api",             text="Cited source",             embedding=&#91;1, 0, 0&#93;,             model_version="test",         ).model_dump(mode="json")`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 35

```text
        ).model_dump(mode="json")
```

Close the multi-line expression for the surrounding statement. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 36

```text
        assert (
```

Require `http.post("/documents", headers=headers, json={"documents": &#91;doc&#93;}).json()&#91;"rows"&#93; == 1`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 37

```text
            http.post("/documents", headers=headers, json={"documents": [doc]}).json()["rows"] == 1
```

Require `http.post("/documents", headers=headers, json={"documents": &#91;doc&#93;}).json()&#91;"rows"&#93; == 1`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 38

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 39

```text
        search = {"embedding": [1, 0, 0], "k": 5, "metadata": {}}
```

Set `search` from `{"embedding": &#91;1, 0, 0&#93;, "k": 5, "metadata": {}}`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 40

```text
        result = http.post("/search", headers=headers, json=search)
```

Set `result` from `http.post("/search", headers=headers, json=search)`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 41

```text
        assert result.status_code == 200
```

Require `result.status_code == 200`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 42

```text
        assert result.json()[0]["document"]["document_id"] == "api"
```

Require `result.json()&#91;0&#93;&#91;"document"&#93;&#91;"document_id"&#93; == "api"`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 43

```text
        assert (
```

Require `http.post(                 "/search", headers={"Authorization": "Bearer " + TOKEN + "other"}, json=search             ).json()             == &#91;&#93;`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 44

```text
            http.post(
```

Require `http.post(                 "/search", headers={"Authorization": "Bearer " + TOKEN + "other"}, json=search             ).json()             == &#91;&#93;`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 45

```text
                "/search", headers={"Authorization": "Bearer " + TOKEN + "other"}, json=search
```

Require `http.post(                 "/search", headers={"Authorization": "Bearer " + TOKEN + "other"}, json=search             ).json()             == &#91;&#93;`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 46

```text
            ).json()
```

Close the multi-line expression for the surrounding statement. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 47

```text
            == []
```

Require `http.post(                 "/search", headers={"Authorization": "Bearer " + TOKEN + "other"}, json=search             ).json()             == &#91;&#93;`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 48

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 49

```text
        rag = http.post("/rag", headers=headers, json=search)
```

Set `rag` from `http.post("/rag", headers=headers, json=search)`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 50

```text
        assert rag.status_code == 200
```

Require `rag.status_code == 200`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 51

```text
        assert rag.json()["sources"][0]["document"]["document_id"] == "api"
```

Require `rag.json()&#91;"sources"&#93;&#91;0&#93;&#91;"document"&#93;&#91;"document_id"&#93; == "api"`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 52

```text
        assert "Cited source" in rag.json()["answer"]
```

Require `"Cited source" in rag.json()&#91;"answer"&#93;`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 53

```text
        denied = http.post(
```

Set `denied` from `http.post(             "/documents", headers=headers, json={"documents": &#91;doc | {"tenant_id": "other"}&#93;}         )`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 54

```text
            "/documents", headers=headers, json={"documents": [doc | {"tenant_id": "other"}]}
```

Set `denied` from `http.post(             "/documents", headers=headers, json={"documents": &#91;doc | {"tenant_id": "other"}&#93;}         )`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 55

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 56

```text
        assert denied.status_code == 403
```

Require `denied.status_code == 403`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 57

```text
        assert (
```

Require `http.post("/search", headers=headers, json=search | {"embedding": &#91;1, 0&#93;}).status_code             == 422`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 58

```text
            http.post("/search", headers=headers, json=search | {"embedding": [1, 0]}).status_code
```

Require `http.post("/search", headers=headers, json=search | {"embedding": &#91;1, 0&#93;}).status_code             == 422`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 59

```text
            == 422
```

Require `http.post("/search", headers=headers, json=search | {"embedding": &#91;1, 0&#93;}).status_code             == 422`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 60

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 61

```text
        assert http.post("/search", headers=headers, json=search | {"k": 0}).status_code == 422
```

Require `http.post("/search", headers=headers, json=search | {"k": 0}).status_code == 422`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 62

```text
        at = datetime(2025, 1, 1, tzinfo=UTC).isoformat()
```

Set `at` from `datetime(2025, 1, 1, tzinfo=UTC).isoformat()`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 63

```text
        event = {
```

Set `event` from `{             "tenant_id": client.config.tenant_id,             "entity_id": "e",             "feature_name": "x",             "event_time": at,             "available_at": at,             "value": 7,         }`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 64

```text
            "tenant_id": client.config.tenant_id,
```

Set `event` from `{             "tenant_id": client.config.tenant_id,             "entity_id": "e",             "feature_name": "x",             "event_time": at,             "available_at": at,             "value": 7,         }`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 65

```text
            "entity_id": "e",
```

Set `event` from `{             "tenant_id": client.config.tenant_id,             "entity_id": "e",             "feature_name": "x",             "event_time": at,             "available_at": at,             "value": 7,         }`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 66

```text
            "feature_name": "x",
```

Set `event` from `{             "tenant_id": client.config.tenant_id,             "entity_id": "e",             "feature_name": "x",             "event_time": at,             "available_at": at,             "value": 7,         }`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 67

```text
            "event_time": at,
```

Set `event` from `{             "tenant_id": client.config.tenant_id,             "entity_id": "e",             "feature_name": "x",             "event_time": at,             "available_at": at,             "value": 7,         }`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 68

```text
            "available_at": at,
```

Set `event` from `{             "tenant_id": client.config.tenant_id,             "entity_id": "e",             "feature_name": "x",             "event_time": at,             "available_at": at,             "value": 7,         }`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 69

```text
            "value": 7,
```

Set `event` from `{             "tenant_id": client.config.tenant_id,             "entity_id": "e",             "feature_name": "x",             "event_time": at,             "available_at": at,             "value": 7,         }`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 70

```text
        }
```

Close the multi-line expression for the surrounding statement. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 71

```text
        assert http.post("/features", headers=headers, json={"events": [event]}).json()["rows"] == 1
```

Require `http.post("/features", headers=headers, json={"events": &#91;event&#93;}).json()&#91;"rows"&#93; == 1`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 72

```text
        result = http.post(
```

Set `result` from `http.post(             "/features/as-of",             headers=headers,             json={"entity_id": "e", "names": &#91;"x", "missing"&#93;, "at": at},         )`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 73

```text
            "/features/as-of",
```

Set `result` from `http.post(             "/features/as-of",             headers=headers,             json={"entity_id": "e", "names": &#91;"x", "missing"&#93;, "at": at},         )`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 74

```text
            headers=headers,
```

Set `result` from `http.post(             "/features/as-of",             headers=headers,             json={"entity_id": "e", "names": &#91;"x", "missing"&#93;, "at": at},         )`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 75

```text
            json={"entity_id": "e", "names": ["x", "missing"], "at": at},
```

Set `result` from `http.post(             "/features/as-of",             headers=headers,             json={"entity_id": "e", "names": &#91;"x", "missing"&#93;, "at": at},         )`. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 76

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 77

```text
        assert result.status_code == 200
```

Require `result.status_code == 200`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 78

```text
        assert [r["value"] for r in result.json()] == [7, None]
```

Require `&#91;r&#91;"value"&#93; for r in result.json()&#93; == &#91;7, None&#93;`; a false result fails this assertion. Within `test_http_ingest_search_rag_features_and_authorization`.

### Line 79

```text

```

Separate logical steps without changing execution.

### Line 80

```text

```

Separate logical steps without changing execution.

### Line 81

```text
def test_cli_json_workflow(
```

Define `test_cli_json_workflow(client: FabricClient, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture&#91;str&#93;)` with return type `None`.

### Line 82

```text
    client: FabricClient,
```

Define `test_cli_json_workflow(client: FabricClient, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture&#91;str&#93;)` with return type `None`.

### Line 83

```text
    monkeypatch: pytest.MonkeyPatch,
```

Define `test_cli_json_workflow(client: FabricClient, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture&#91;str&#93;)` with return type `None`.

### Line 84

```text
    tmp_path: Path,
```

Define `test_cli_json_workflow(client: FabricClient, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture&#91;str&#93;)` with return type `None`.

### Line 85

```text
    capsys: pytest.CaptureFixture[str],
```

Define `test_cli_json_workflow(client: FabricClient, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture&#91;str&#93;)` with return type `None`.

### Line 86

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 87

```text
    for key, value in client.config.model_dump(exclude={"password"}).items():
```

Process each `key, value` from `client.config.model_dump(exclude={"password"}).items()`. Within `test_cli_json_workflow`.

### Line 88

```text
        monkeypatch.setenv("FABRIC_" + key.upper(), str(value))
```

Evaluate `monkeypatch.setenv("FABRIC_" + key.upper(), str(value))` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 89

```text
    data = tmp_path / "synthetic.json"
```

Set `data` from `tmp_path / "synthetic.json"`. Within `test_cli_json_workflow`.

### Line 90

```text
    data.write_text(
```

Evaluate `data.write_text(         json.dumps(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id="cli",                     text="CLI source",                     embedding=&#91;1, 0, 0&#93;,                     model_version="test",                 ).model_dump(mode="json")             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 91

```text
        json.dumps(
```

Evaluate `data.write_text(         json.dumps(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id="cli",                     text="CLI source",                     embedding=&#91;1, 0, 0&#93;,                     model_version="test",                 ).model_dump(mode="json")             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 92

```text
            [
```

Evaluate `data.write_text(         json.dumps(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id="cli",                     text="CLI source",                     embedding=&#91;1, 0, 0&#93;,                     model_version="test",                 ).model_dump(mode="json")             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 93

```text
                Document(
```

Evaluate `data.write_text(         json.dumps(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id="cli",                     text="CLI source",                     embedding=&#91;1, 0, 0&#93;,                     model_version="test",                 ).model_dump(mode="json")             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 94

```text
                    tenant_id=client.config.tenant_id,
```

Evaluate `data.write_text(         json.dumps(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id="cli",                     text="CLI source",                     embedding=&#91;1, 0, 0&#93;,                     model_version="test",                 ).model_dump(mode="json")             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 95

```text
                    document_id="cli",
```

Evaluate `data.write_text(         json.dumps(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id="cli",                     text="CLI source",                     embedding=&#91;1, 0, 0&#93;,                     model_version="test",                 ).model_dump(mode="json")             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 96

```text
                    text="CLI source",
```

Evaluate `data.write_text(         json.dumps(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id="cli",                     text="CLI source",                     embedding=&#91;1, 0, 0&#93;,                     model_version="test",                 ).model_dump(mode="json")             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 97

```text
                    embedding=[1, 0, 0],
```

Evaluate `data.write_text(         json.dumps(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id="cli",                     text="CLI source",                     embedding=&#91;1, 0, 0&#93;,                     model_version="test",                 ).model_dump(mode="json")             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 98

```text
                    model_version="test",
```

Evaluate `data.write_text(         json.dumps(             &#91;                 Document(                     tenant_id=client.config.tenant_id,                     document_id="cli",                     text="CLI source",                     embedding=&#91;1, 0, 0&#93;,                     model_version="test",                 ).model_dump(mode="json")             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 99

```text
                ).model_dump(mode="json")
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 100

```text
            ]
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 101

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 102

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 103

```text
    for arguments, expected in [
```

Process each `arguments, expected` from `&#91;         (&#91;"init"&#93;, "initialized"),         (&#91;"ingest", str(data)&#93;, "query_ids"),         (&#91;"search", "--vector", "&#91;1,0,0&#93;"&#93;, "cli"),         (&#91;"rag", "--vector", "&#91;1,0,0&#93;"&#93;, "CLI source"),     &#93;`. Within `test_cli_json_workflow`.

### Line 104

```text
        (["init"], "initialized"),
```

Process each `arguments, expected` from `&#91;         (&#91;"init"&#93;, "initialized"),         (&#91;"ingest", str(data)&#93;, "query_ids"),         (&#91;"search", "--vector", "&#91;1,0,0&#93;"&#93;, "cli"),         (&#91;"rag", "--vector", "&#91;1,0,0&#93;"&#93;, "CLI source"),     &#93;`. Within `test_cli_json_workflow`.

### Line 105

```text
        (["ingest", str(data)], "query_ids"),
```

Process each `arguments, expected` from `&#91;         (&#91;"init"&#93;, "initialized"),         (&#91;"ingest", str(data)&#93;, "query_ids"),         (&#91;"search", "--vector", "&#91;1,0,0&#93;"&#93;, "cli"),         (&#91;"rag", "--vector", "&#91;1,0,0&#93;"&#93;, "CLI source"),     &#93;`. Within `test_cli_json_workflow`.

### Line 106

```text
        (["search", "--vector", "[1,0,0]"], "cli"),
```

Process each `arguments, expected` from `&#91;         (&#91;"init"&#93;, "initialized"),         (&#91;"ingest", str(data)&#93;, "query_ids"),         (&#91;"search", "--vector", "&#91;1,0,0&#93;"&#93;, "cli"),         (&#91;"rag", "--vector", "&#91;1,0,0&#93;"&#93;, "CLI source"),     &#93;`. Within `test_cli_json_workflow`.

### Line 107

```text
        (["rag", "--vector", "[1,0,0]"], "CLI source"),
```

Process each `arguments, expected` from `&#91;         (&#91;"init"&#93;, "initialized"),         (&#91;"ingest", str(data)&#93;, "query_ids"),         (&#91;"search", "--vector", "&#91;1,0,0&#93;"&#93;, "cli"),         (&#91;"rag", "--vector", "&#91;1,0,0&#93;"&#93;, "CLI source"),     &#93;`. Within `test_cli_json_workflow`.

### Line 108

```text
    ]:
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 109

```text
        monkeypatch.setattr(sys, "argv", ["fabric", *arguments])
```

Evaluate `monkeypatch.setattr(sys, "argv", &#91;"fabric", *arguments&#93;)` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 110

```text
        main()
```

Evaluate `main()` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 111

```text
        assert expected in capsys.readouterr().out
```

Require `expected in capsys.readouterr().out`; a false result fails this assertion. Within `test_cli_json_workflow`.

### Line 112

```text
    event_file = tmp_path / "features.json"
```

Set `event_file` from `tmp_path / "features.json"`. Within `test_cli_json_workflow`.

### Line 113

```text
    event_file.write_text(
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 114

```text
        json.dumps(
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 115

```text
            [
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 116

```text
                {
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 117

```text
                    "tenant_id": client.config.tenant_id,
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 118

```text
                    "entity_id": "e",
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 119

```text
                    "feature_name": "x",
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 120

```text
                    "event_time": "2025-01-01T00:00:00Z",
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 121

```text
                    "available_at": "2025-01-01T00:00:00Z",
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 122

```text
                    "value": 7,
```

Evaluate `event_file.write_text(         json.dumps(             &#91;                 {                     "tenant_id": client.config.tenant_id,                     "entity_id": "e",                     "feature_name": "x",                     "event_time": "2025-01-01T00:00:00Z",                     "available_at": "2025-01-01T00:00:00Z",                     "value": 7,                 }             &#93;         )     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 123

```text
                }
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 124

```text
            ]
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 125

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 126

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 127

```text
    monkeypatch.setattr(sys, "argv", ["fabric", "features-load", str(event_file)])
```

Evaluate `monkeypatch.setattr(sys, "argv", &#91;"fabric", "features-load", str(event_file)&#93;)` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 128

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 129

```text
    assert json.loads(capsys.readouterr().out)["rows"] == 1
```

Require `json.loads(capsys.readouterr().out)&#91;"rows"&#93; == 1`; a false result fails this assertion. Within `test_cli_json_workflow`.

### Line 130

```text
    monkeypatch.setattr(
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 131

```text
        sys,
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 132

```text
        "argv",
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 133

```text
        [
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 134

```text
            "fabric",
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 135

```text
            "features-as-of",
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 136

```text
            "--entity",
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 137

```text
            "e",
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 138

```text
            "--at",
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 139

```text
            "2025-01-02T00:00:00Z",
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 140

```text
            "--names",
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 141

```text
            "x",
```

Evaluate `monkeypatch.setattr(         sys,         "argv",         &#91;             "fabric",             "features-as-of",             "--entity",             "e",             "--at",             "2025-01-02T00:00:00Z",             "--names",             "x",         &#93;,     )` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 142

```text
        ],
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 143

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_cli_json_workflow`.

### Line 144

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 145

```text
    assert json.loads(capsys.readouterr().out)[0]["value"] == 7
```

Require `json.loads(capsys.readouterr().out)&#91;0&#93;&#91;"value"&#93; == 7`; a false result fails this assertion. Within `test_cli_json_workflow`.

### Line 146

```text
    monkeypatch.setattr(sys, "argv", ["fabric", "ingest", str(tmp_path / "absent")])
```

Evaluate `monkeypatch.setattr(sys, "argv", &#91;"fabric", "ingest", str(tmp_path / "absent")&#93;)` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 147

```text
    with pytest.raises(SystemExit) as failure:
```

Enter resource context `pytest.raises(SystemExit)` and run its cleanup on exit. Within `test_cli_json_workflow`.

### Line 148

```text
        main()
```

Evaluate `main()` for its documented operation or side effect. Within `test_cli_json_workflow`.

### Line 149

```text
    assert failure.value.code == 1
```

Require `failure.value.code == 1`; a false result fails this assertion. Within `test_cli_json_workflow`.

### Line 150

```text
    assert "operation failed" in capsys.readouterr().err
```

Require `"operation failed" in capsys.readouterr().err`; a false result fails this assertion. Within `test_cli_json_workflow`.
