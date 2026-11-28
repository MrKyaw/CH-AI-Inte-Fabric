"""HTTP and CLI acceptance journeys run against the real isolated database fixture."""

import json
import sys
from datetime import UTC, datetime
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from ai_fabric import Document, FabricClient
from ai_fabric.api import create_app
from ai_fabric.cli import main

pytestmark = pytest.mark.integration
TOKEN = "synthetic-test-token-12345"


def test_http_ingest_search_rag_features_and_authorization(client: FabricClient) -> None:
    app = create_app(
        client.config, tokens={TOKEN: client.config.tenant_id, TOKEN + "other": "other"}
    )
    headers = {"Authorization": "Bearer " + TOKEN}
    with TestClient(app) as http:
        assert http.get("/health").json() == {"status": "ok"}
        assert http.get("/ready").status_code == 401
        assert http.get("/ready", headers=headers).status_code == 200
        assert http.get("/openapi.json").status_code == 200
        doc = Document(
            tenant_id=client.config.tenant_id,
            document_id="api",
            text="Cited source",
            embedding=[1, 0, 0],
            model_version="test",
        ).model_dump(mode="json")
        assert (
            http.post("/documents", headers=headers, json={"documents": [doc]}).json()["rows"] == 1
        )
        search = {"embedding": [1, 0, 0], "k": 5, "metadata": {}}
        result = http.post("/search", headers=headers, json=search)
        assert result.status_code == 200
        assert result.json()[0]["document"]["document_id"] == "api"
        assert (
            http.post(
                "/search", headers={"Authorization": "Bearer " + TOKEN + "other"}, json=search
            ).json()
            == []
        )
        rag = http.post("/rag", headers=headers, json=search)
        assert rag.status_code == 200
        assert rag.json()["sources"][0]["document"]["document_id"] == "api"
        assert "Cited source" in rag.json()["answer"]
        denied = http.post(
            "/documents", headers=headers, json={"documents": [doc | {"tenant_id": "other"}]}
        )
        assert denied.status_code == 403
        assert (
            http.post("/search", headers=headers, json=search | {"embedding": [1, 0]}).status_code
            == 422
        )
        assert http.post("/search", headers=headers, json=search | {"k": 0}).status_code == 422
        at = datetime(2025, 1, 1, tzinfo=UTC).isoformat()
        event = {
            "tenant_id": client.config.tenant_id,
            "entity_id": "e",
            "feature_name": "x",
            "event_time": at,
            "available_at": at,
            "value": 7,
        }
        assert http.post("/features", headers=headers, json={"events": [event]}).json()["rows"] == 1
        result = http.post(
            "/features/as-of",
            headers=headers,
            json={"entity_id": "e", "names": ["x", "missing"], "at": at},
        )
        assert result.status_code == 200
        assert [r["value"] for r in result.json()] == [7, None]


def test_cli_json_workflow(
    client: FabricClient,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    for key, value in client.config.model_dump(exclude={"password"}).items():
        monkeypatch.setenv("FABRIC_" + key.upper(), str(value))
    data = tmp_path / "synthetic.json"
    data.write_text(
        json.dumps(
            [
                Document(
                    tenant_id=client.config.tenant_id,
                    document_id="cli",
                    text="CLI source",
                    embedding=[1, 0, 0],
                    model_version="test",
                ).model_dump(mode="json")
            ]
        )
    )
    for arguments, expected in [
        (["init"], "initialized"),
        (["ingest", str(data)], "query_ids"),
        (["search", "--vector", "[1,0,0]"], "cli"),
        (["rag", "--vector", "[1,0,0]"], "CLI source"),
    ]:
        monkeypatch.setattr(sys, "argv", ["fabric", *arguments])
        main()
        assert expected in capsys.readouterr().out
    event_file = tmp_path / "features.json"
    event_file.write_text(
        json.dumps(
            [
                {
                    "tenant_id": client.config.tenant_id,
                    "entity_id": "e",
                    "feature_name": "x",
                    "event_time": "2025-01-01T00:00:00Z",
                    "available_at": "2025-01-01T00:00:00Z",
                    "value": 7,
                }
            ]
        )
    )
    monkeypatch.setattr(sys, "argv", ["fabric", "features-load", str(event_file)])
    main()
    assert json.loads(capsys.readouterr().out)["rows"] == 1
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "fabric",
            "features-as-of",
            "--entity",
            "e",
            "--at",
            "2025-01-02T00:00:00Z",
            "--names",
            "x",
        ],
    )
    main()
    assert json.loads(capsys.readouterr().out)[0]["value"] == 7
    monkeypatch.setattr(sys, "argv", ["fabric", "ingest", str(tmp_path / "absent")])
    with pytest.raises(SystemExit) as failure:
        main()
    assert failure.value.code == 1
    assert "operation failed" in capsys.readouterr().err
