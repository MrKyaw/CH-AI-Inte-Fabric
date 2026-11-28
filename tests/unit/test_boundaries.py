"""HTTP authentication, safe failures, CLI dispatch and payload-free tracing."""

import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

from ai_fabric import FabricConfig, QueryError
from ai_fabric.api import create_app
from ai_fabric.cli import main
from ai_fabric.telemetry import operation


@pytest.mark.parametrize("credentials", [{"short": "demo"}, {"long-enough-test-token": ""}, []])
def test_api_rejects_invalid_credential_configuration(credentials: object) -> None:
    with pytest.raises(ValueError):
        create_app(FabricConfig(), tokens=credentials)


def test_http_authentication_and_error_redaction(monkeypatch: pytest.MonkeyPatch) -> None:
    config = FabricConfig(dimensions=3, model_version="test")
    transport = Mock()
    transport.__enter__ = Mock(return_value=transport)
    transport.__exit__ = Mock(return_value=False)
    factory = Mock(return_value=transport)
    monkeypatch.setattr("ai_fabric.api.FabricClient", factory)
    token = "synthetic-token-for-unit-tests"
    with TestClient(create_app(config, tokens={token: "tenant-a"})) as http:
        assert http.get("/health").json() == {"status": "ok"}
        for headers in ({}, {"Authorization": token}, {"Authorization": "Bearer wrong"}):
            assert http.get("/ready", headers=headers).status_code == 401
        headers = {"Authorization": "Bearer " + token}
        assert http.get("/ready", headers=headers).status_code == 200
        assert factory.call_args.args[0].tenant_id == "tenant-a"
        transport.query.side_effect = QueryError("safe outage", query_id="correlation")
        response = http.get("/ready", headers=headers)
        assert response.status_code == 503
        assert response.json() == {"detail": "safe outage", "query_id": "correlation"}
        transport.search_vectors.side_effect = ValueError("sensitive-query")
        response = http.post("/search", headers=headers, json={"embedding": [1, 0, 0]})
        assert response.status_code == 422
        assert "sensitive-query" not in response.text
        response = http.post(
            "/search", headers=headers, json={"embedding": "sensitive-payload-that-must-not-echo"}
        )
        assert response.status_code == 422
        assert "sensitive-payload" not in response.text


def test_cli_serve_dispatch(monkeypatch: pytest.MonkeyPatch) -> None:
    server = Mock()
    monkeypatch.setattr("uvicorn.run", server)
    monkeypatch.setattr(sys, "argv", ["fabric", "serve", "--port", "18081"])
    main()
    assert server.call_args.kwargs == {"host": "127.0.0.1", "port": 18081, "limit_concurrency": 20}


def test_traces_do_not_capture_sensitive_exception(monkeypatch: pytest.MonkeyPatch) -> None:
    exporter = InMemorySpanExporter()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    monkeypatch.setattr("ai_fabric.telemetry.tracer", provider.get_tracer("unit"))
    duration, failures = Mock(), Mock()
    monkeypatch.setattr("ai_fabric.telemetry.duration", duration)
    monkeypatch.setattr("ai_fabric.telemetry.failures", failures)
    with operation("query"):
        pass
    with pytest.raises(RuntimeError):
        with operation("query"):
            raise RuntimeError("sensitive document and credential")
    spans = exporter.get_finished_spans()
    assert len(spans) == 2
    assert all(not span.events for span in spans)
    assert all("sensitive" not in str(span.to_json()) for span in spans)
    assert duration.record.call_count == 2
    failures.add.assert_called_once_with(1, {"fabric.operation": "query"})
    provider.shutdown()


def test_http_capacity_bounds_clients_and_releases_after_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    started, release = threading.Event(), threading.Event()
    driver = Mock()
    driver.__enter__ = Mock(return_value=driver)
    driver.__exit__ = Mock(return_value=False)
    factory = Mock(return_value=driver)
    monkeypatch.setattr("ai_fabric.api.FabricClient", factory)
    token = "synthetic-capacity-test-token"
    headers = {"Authorization": "Bearer " + token}

    def blocking_query(*args: object, **kwargs: object) -> None:
        started.set()
        assert release.wait(5), "capacity test release event timed out"

    driver.query.side_effect = blocking_query
    app = create_app(FabricConfig(max_concurrency=1), tokens={token: "demo"})
    with TestClient(app) as http, ThreadPoolExecutor(max_workers=1) as workers:
        first = workers.submit(http.get, "/ready", headers=headers)
        try:
            assert started.wait(3), "first authenticated request did not start"
            overloaded = http.get("/ready", headers=headers)
            assert overloaded.status_code == 503
            assert overloaded.json() == {"detail": "request capacity exhausted"}
            factory.assert_called_once()
            assert http.get("/ready").status_code == 401
        finally:
            release.set()
        assert first.result(timeout=5).status_code == 200
        driver.query.side_effect = QueryError("safe failure")
        failed = http.get("/ready", headers=headers)
        assert failed.status_code == 503
        driver.query.side_effect = None
        assert http.get("/ready", headers=headers).status_code == 200
        assert factory.call_count == 3
        invalid = http.post(
            "/documents",
            headers=headers,
            json={"documents": [{"text": "sensitive-document-that-must-not-echo"}]},
        )
        assert invalid.status_code == 422
        assert "sensitive-document" not in invalid.text
        assert http.get("/ready", headers=headers).status_code == 200


def test_http_capacity_recovers_after_constructor_failure(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    driver = Mock()
    driver.__enter__ = Mock(return_value=driver)
    driver.__exit__ = Mock(return_value=False)
    factory = Mock(side_effect=[QueryError("safe connection failure"), driver])
    monkeypatch.setattr("ai_fabric.api.FabricClient", factory)
    token = "synthetic-recovery-test-token"
    headers = {"Authorization": "Bearer " + token}
    app = create_app(FabricConfig(max_concurrency=1), tokens={token: "demo"})
    with TestClient(app) as http:
        assert http.get("/ready", headers=headers).status_code == 503
        assert http.get("/ready", headers=headers).status_code == 200
    assert factory.call_count == 2
