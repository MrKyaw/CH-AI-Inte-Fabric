# `tests/unit/test_boundaries.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `6a3b7379ffe9aee9faabcca8324776a1933e03db4c7ae6d2f25bcb94a5a25920` · 146 source lines.

[Source](../../../../tests/unit/test_boundaries.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""HTTP authentication, safe failures, CLI dispatch and payload-free tracing."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import sys
```

Load dependencies: `sys`. At module initialization.

### Line 4

```text
import threading
```

Load dependencies: `threading`. At module initialization.

### Line 5

```text
from concurrent.futures import ThreadPoolExecutor
```

Import `ThreadPoolExecutor` from `concurrent.futures`. At module initialization.

### Line 6

```text
from unittest.mock import Mock
```

Import `Mock` from `unittest.mock`. At module initialization.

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
from opentelemetry.sdk.trace import TracerProvider
```

Import `TracerProvider` from `opentelemetry.sdk.trace`. At module initialization.

### Line 11

```text
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
```

Import `SimpleSpanProcessor` from `opentelemetry.sdk.trace.export`. At module initialization.

### Line 12

```text
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
```

Import `InMemorySpanExporter` from `opentelemetry.sdk.trace.export.in_memory_span_exporter`. At module initialization.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text
from ai_fabric import FabricConfig, QueryError
```

Import `FabricConfig, QueryError` from `ai_fabric`. At module initialization.

### Line 15

```text
from ai_fabric.api import create_app
```

Import `create_app` from `ai_fabric.api`. At module initialization.

### Line 16

```text
from ai_fabric.cli import main
```

Import `main` from `ai_fabric.cli`. At module initialization.

### Line 17

```text
from ai_fabric.telemetry import operation
```

Import `operation` from `ai_fabric.telemetry`. At module initialization.

### Line 18

```text

```

Separate logical steps without changing execution.

### Line 19

```text

```

Separate logical steps without changing execution.

### Line 20

```text
@pytest.mark.parametrize("credentials", [{"short": "demo"}, {"long-enough-test-token": ""}, []])
```

Complete Python expression syntax used by the surrounding operation.

### Line 21

```text
def test_api_rejects_invalid_credential_configuration(credentials: object) -> None:
```

Define `test_api_rejects_invalid_credential_configuration(credentials: object)` with return type `None`.

### Line 22

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_api_rejects_invalid_credential_configuration`.

### Line 23

```text
        create_app(FabricConfig(), tokens=credentials)
```

Evaluate `create_app(FabricConfig(), tokens=credentials)` for its documented operation or side effect. Within `test_api_rejects_invalid_credential_configuration`.

### Line 24

```text

```

Separate logical steps without changing execution.

### Line 25

```text

```

Separate logical steps without changing execution.

### Line 26

```text
def test_http_authentication_and_error_redaction(monkeypatch: pytest.MonkeyPatch) -> None:
```

Define `test_http_authentication_and_error_redaction(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 27

```text
    config = FabricConfig(dimensions=3, model_version="test")
```

Set `config` from `FabricConfig(dimensions=3, model_version="test")`. Within `test_http_authentication_and_error_redaction`.

### Line 28

```text
    transport = Mock()
```

Set `transport` from `Mock()`. Within `test_http_authentication_and_error_redaction`.

### Line 29

```text
    transport.__enter__ = Mock(return_value=transport)
```

Set `transport.__enter__` from `Mock(return_value=transport)`. Within `test_http_authentication_and_error_redaction`.

### Line 30

```text
    transport.__exit__ = Mock(return_value=False)
```

Set `transport.__exit__` from `Mock(return_value=False)`. Within `test_http_authentication_and_error_redaction`.

### Line 31

```text
    factory = Mock(return_value=transport)
```

Set `factory` from `Mock(return_value=transport)`. Within `test_http_authentication_and_error_redaction`.

### Line 32

```text
    monkeypatch.setattr("ai_fabric.api.FabricClient", factory)
```

Evaluate `monkeypatch.setattr("ai_fabric.api.FabricClient", factory)` for its documented operation or side effect. Within `test_http_authentication_and_error_redaction`.

### Line 33

```text
    token = "synthetic-token-for-unit-tests"
```

Set `token` from `"synthetic-token-for-unit-tests"`. Within `test_http_authentication_and_error_redaction`.

### Line 34

```text
    with TestClient(create_app(config, tokens={token: "tenant-a"})) as http:
```

Enter resource context `TestClient(create_app(config, tokens={token: "tenant-a"}))` and run its cleanup on exit. Within `test_http_authentication_and_error_redaction`.

### Line 35

```text
        assert http.get("/health").json() == {"status": "ok"}
```

Require `http.get("/health").json() == {"status": "ok"}`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 36

```text
        for headers in ({}, {"Authorization": token}, {"Authorization": "Bearer wrong"}):
```

Process each `headers` from `({}, {"Authorization": token}, {"Authorization": "Bearer wrong"})`. Within `test_http_authentication_and_error_redaction`.

### Line 37

```text
            assert http.get("/ready", headers=headers).status_code == 401
```

Require `http.get("/ready", headers=headers).status_code == 401`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 38

```text
        headers = {"Authorization": "Bearer " + token}
```

Set `headers` from `{"Authorization": "Bearer " + token}`. Within `test_http_authentication_and_error_redaction`.

### Line 39

```text
        assert http.get("/ready", headers=headers).status_code == 200
```

Require `http.get("/ready", headers=headers).status_code == 200`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 40

```text
        assert factory.call_args.args[0].tenant_id == "tenant-a"
```

Require `factory.call_args.args&#91;0&#93;.tenant_id == "tenant-a"`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 41

```text
        transport.query.side_effect = QueryError("safe outage", query_id="correlation")
```

Set `transport.query.side_effect` from `QueryError("safe outage", query_id="correlation")`. Within `test_http_authentication_and_error_redaction`.

### Line 42

```text
        response = http.get("/ready", headers=headers)
```

Set `response` from `http.get("/ready", headers=headers)`. Within `test_http_authentication_and_error_redaction`.

### Line 43

```text
        assert response.status_code == 503
```

Require `response.status_code == 503`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 44

```text
        assert response.json() == {"detail": "safe outage", "query_id": "correlation"}
```

Require `response.json() == {"detail": "safe outage", "query_id": "correlation"}`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 45

```text
        transport.search_vectors.side_effect = ValueError("sensitive-query")
```

Set `transport.search_vectors.side_effect` from `ValueError("sensitive-query")`. Within `test_http_authentication_and_error_redaction`.

### Line 46

```text
        response = http.post("/search", headers=headers, json={"embedding": [1, 0, 0]})
```

Set `response` from `http.post("/search", headers=headers, json={"embedding": &#91;1, 0, 0&#93;})`. Within `test_http_authentication_and_error_redaction`.

### Line 47

```text
        assert response.status_code == 422
```

Require `response.status_code == 422`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 48

```text
        assert "sensitive-query" not in response.text
```

Require `"sensitive-query" not in response.text`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 49

```text
        response = http.post(
```

Set `response` from `http.post(             "/search", headers=headers, json={"embedding": "sensitive-payload-that-must-not-echo"}         )`. Within `test_http_authentication_and_error_redaction`.

### Line 50

```text
            "/search", headers=headers, json={"embedding": "sensitive-payload-that-must-not-echo"}
```

Set `response` from `http.post(             "/search", headers=headers, json={"embedding": "sensitive-payload-that-must-not-echo"}         )`. Within `test_http_authentication_and_error_redaction`.

### Line 51

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_http_authentication_and_error_redaction`.

### Line 52

```text
        assert response.status_code == 422
```

Require `response.status_code == 422`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 53

```text
        assert "sensitive-payload" not in response.text
```

Require `"sensitive-payload" not in response.text`; a false result fails this assertion. Within `test_http_authentication_and_error_redaction`.

### Line 54

```text

```

Separate logical steps without changing execution.

### Line 55

```text

```

Separate logical steps without changing execution.

### Line 56

```text
def test_cli_serve_dispatch(monkeypatch: pytest.MonkeyPatch) -> None:
```

Define `test_cli_serve_dispatch(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 57

```text
    server = Mock()
```

Set `server` from `Mock()`. Within `test_cli_serve_dispatch`.

### Line 58

```text
    monkeypatch.setattr("uvicorn.run", server)
```

Evaluate `monkeypatch.setattr("uvicorn.run", server)` for its documented operation or side effect. Within `test_cli_serve_dispatch`.

### Line 59

```text
    monkeypatch.setattr(sys, "argv", ["fabric", "serve", "--port", "18081"])
```

Evaluate `monkeypatch.setattr(sys, "argv", &#91;"fabric", "serve", "--port", "18081"&#93;)` for its documented operation or side effect. Within `test_cli_serve_dispatch`.

### Line 60

```text
    main()
```

Evaluate `main()` for its documented operation or side effect. Within `test_cli_serve_dispatch`.

### Line 61

```text
    assert server.call_args.kwargs == {"host": "127.0.0.1", "port": 18081, "limit_concurrency": 20}
```

Require `server.call_args.kwargs == {"host": "127.0.0.1", "port": 18081, "limit_concurrency": 20}`; a false result fails this assertion. Within `test_cli_serve_dispatch`.

### Line 62

```text

```

Separate logical steps without changing execution.

### Line 63

```text

```

Separate logical steps without changing execution.

### Line 64

```text
def test_traces_do_not_capture_sensitive_exception(monkeypatch: pytest.MonkeyPatch) -> None:
```

Define `test_traces_do_not_capture_sensitive_exception(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 65

```text
    exporter = InMemorySpanExporter()
```

Set `exporter` from `InMemorySpanExporter()`. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 66

```text
    provider = TracerProvider()
```

Set `provider` from `TracerProvider()`. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 67

```text
    provider.add_span_processor(SimpleSpanProcessor(exporter))
```

Evaluate `provider.add_span_processor(SimpleSpanProcessor(exporter))` for its documented operation or side effect. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 68

```text
    monkeypatch.setattr("ai_fabric.telemetry.tracer", provider.get_tracer("unit"))
```

Evaluate `monkeypatch.setattr("ai_fabric.telemetry.tracer", provider.get_tracer("unit"))` for its documented operation or side effect. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 69

```text
    duration, failures = Mock(), Mock()
```

Set `duration, failures` from `Mock(), Mock()`. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 70

```text
    monkeypatch.setattr("ai_fabric.telemetry.duration", duration)
```

Evaluate `monkeypatch.setattr("ai_fabric.telemetry.duration", duration)` for its documented operation or side effect. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 71

```text
    monkeypatch.setattr("ai_fabric.telemetry.failures", failures)
```

Evaluate `monkeypatch.setattr("ai_fabric.telemetry.failures", failures)` for its documented operation or side effect. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 72

```text
    with operation("query"):
```

Enter resource context `operation("query")` and run its cleanup on exit. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 73

```text
        pass
```

Leave this intentionally empty definition or branch without additional behavior. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 74

```text
    with pytest.raises(RuntimeError):
```

Enter resource context `pytest.raises(RuntimeError)` and run its cleanup on exit. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 75

```text
        with operation("query"):
```

Enter resource context `operation("query")` and run its cleanup on exit. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 76

```text
            raise RuntimeError("sensitive document and credential")
```

Stop this path with `RuntimeError("sensitive document and credential")`; preserve the failure rather than reporting success. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 77

```text
    spans = exporter.get_finished_spans()
```

Set `spans` from `exporter.get_finished_spans()`. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 78

```text
    assert len(spans) == 2
```

Require `len(spans) == 2`; a false result fails this assertion. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 79

```text
    assert all(not span.events for span in spans)
```

Require `all(not span.events for span in spans)`; a false result fails this assertion. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 80

```text
    assert all("sensitive" not in str(span.to_json()) for span in spans)
```

Require `all("sensitive" not in str(span.to_json()) for span in spans)`; a false result fails this assertion. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 81

```text
    assert duration.record.call_count == 2
```

Require `duration.record.call_count == 2`; a false result fails this assertion. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 82

```text
    failures.add.assert_called_once_with(1, {"fabric.operation": "query"})
```

Evaluate `failures.add.assert_called_once_with(1, {"fabric.operation": "query"})` for its documented operation or side effect. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 83

```text
    provider.shutdown()
```

Evaluate `provider.shutdown()` for its documented operation or side effect. Within `test_traces_do_not_capture_sensitive_exception`.

### Line 84

```text

```

Separate logical steps without changing execution.

### Line 85

```text

```

Separate logical steps without changing execution.

### Line 86

```text
def test_http_capacity_bounds_clients_and_releases_after_error(
```

Define `test_http_capacity_bounds_clients_and_releases_after_error(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 87

```text
    monkeypatch: pytest.MonkeyPatch,
```

Define `test_http_capacity_bounds_clients_and_releases_after_error(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 88

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 89

```text
    started, release = threading.Event(), threading.Event()
```

Set `started, release` from `threading.Event(), threading.Event()`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 90

```text
    driver = Mock()
```

Set `driver` from `Mock()`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 91

```text
    driver.__enter__ = Mock(return_value=driver)
```

Set `driver.__enter__` from `Mock(return_value=driver)`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 92

```text
    driver.__exit__ = Mock(return_value=False)
```

Set `driver.__exit__` from `Mock(return_value=False)`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 93

```text
    factory = Mock(return_value=driver)
```

Set `factory` from `Mock(return_value=driver)`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 94

```text
    monkeypatch.setattr("ai_fabric.api.FabricClient", factory)
```

Evaluate `monkeypatch.setattr("ai_fabric.api.FabricClient", factory)` for its documented operation or side effect. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 95

```text
    token = "synthetic-capacity-test-token"
```

Set `token` from `"synthetic-capacity-test-token"`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 96

```text
    headers = {"Authorization": "Bearer " + token}
```

Set `headers` from `{"Authorization": "Bearer " + token}`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 97

```text

```

Separate logical steps without changing execution.

### Line 98

```text
    def blocking_query(*args: object, **kwargs: object) -> None:
```

Define `blocking_query(*args: object, **kwargs: object)` with return type `None`.

### Line 99

```text
        started.set()
```

Evaluate `started.set()` for its documented operation or side effect. Within `blocking_query`.

### Line 100

```text
        assert release.wait(5), "capacity test release event timed out"
```

Require `release.wait(5)`; a false result fails this assertion. Within `blocking_query`.

### Line 101

```text

```

Separate logical steps without changing execution.

### Line 102

```text
    driver.query.side_effect = blocking_query
```

Set `driver.query.side_effect` from `blocking_query`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 103

```text
    app = create_app(FabricConfig(max_concurrency=1), tokens={token: "demo"})
```

Set `app` from `create_app(FabricConfig(max_concurrency=1), tokens={token: "demo"})`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 104

```text
    with TestClient(app) as http, ThreadPoolExecutor(max_workers=1) as workers:
```

Enter resource context `TestClient(app), ThreadPoolExecutor(max_workers=1)` and run its cleanup on exit. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 105

```text
        first = workers.submit(http.get, "/ready", headers=headers)
```

Set `first` from `workers.submit(http.get, "/ready", headers=headers)`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 106

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 107

```text
            assert started.wait(3), "first authenticated request did not start"
```

Require `started.wait(3)`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 108

```text
            overloaded = http.get("/ready", headers=headers)
```

Set `overloaded` from `http.get("/ready", headers=headers)`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 109

```text
            assert overloaded.status_code == 503
```

Require `overloaded.status_code == 503`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 110

```text
            assert overloaded.json() == {"detail": "request capacity exhausted"}
```

Require `overloaded.json() == {"detail": "request capacity exhausted"}`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 111

```text
            factory.assert_called_once()
```

Evaluate `factory.assert_called_once()` for its documented operation or side effect. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 112

```text
            assert http.get("/ready").status_code == 401
```

Require `http.get("/ready").status_code == 401`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 113

```text
        finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 114

```text
            release.set()
```

Evaluate `release.set()` for its documented operation or side effect. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 115

```text
        assert first.result(timeout=5).status_code == 200
```

Require `first.result(timeout=5).status_code == 200`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 116

```text
        driver.query.side_effect = QueryError("safe failure")
```

Set `driver.query.side_effect` from `QueryError("safe failure")`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 117

```text
        failed = http.get("/ready", headers=headers)
```

Set `failed` from `http.get("/ready", headers=headers)`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 118

```text
        assert failed.status_code == 503
```

Require `failed.status_code == 503`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 119

```text
        driver.query.side_effect = None
```

Set `driver.query.side_effect` from `None`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 120

```text
        assert http.get("/ready", headers=headers).status_code == 200
```

Require `http.get("/ready", headers=headers).status_code == 200`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 121

```text
        assert factory.call_count == 3
```

Require `factory.call_count == 3`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 122

```text
        invalid = http.post(
```

Set `invalid` from `http.post(             "/documents",             headers=headers,             json={"documents": &#91;{"text": "sensitive-document-that-must-not-echo"}&#93;},         )`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 123

```text
            "/documents",
```

Set `invalid` from `http.post(             "/documents",             headers=headers,             json={"documents": &#91;{"text": "sensitive-document-that-must-not-echo"}&#93;},         )`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 124

```text
            headers=headers,
```

Set `invalid` from `http.post(             "/documents",             headers=headers,             json={"documents": &#91;{"text": "sensitive-document-that-must-not-echo"}&#93;},         )`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 125

```text
            json={"documents": [{"text": "sensitive-document-that-must-not-echo"}]},
```

Set `invalid` from `http.post(             "/documents",             headers=headers,             json={"documents": &#91;{"text": "sensitive-document-that-must-not-echo"}&#93;},         )`. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 126

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 127

```text
        assert invalid.status_code == 422
```

Require `invalid.status_code == 422`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 128

```text
        assert "sensitive-document" not in invalid.text
```

Require `"sensitive-document" not in invalid.text`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 129

```text
        assert http.get("/ready", headers=headers).status_code == 200
```

Require `http.get("/ready", headers=headers).status_code == 200`; a false result fails this assertion. Within `test_http_capacity_bounds_clients_and_releases_after_error`.

### Line 130

```text

```

Separate logical steps without changing execution.

### Line 131

```text

```

Separate logical steps without changing execution.

### Line 132

```text
def test_http_capacity_recovers_after_constructor_failure(
```

Define `test_http_capacity_recovers_after_constructor_failure(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 133

```text
    monkeypatch: pytest.MonkeyPatch,
```

Define `test_http_capacity_recovers_after_constructor_failure(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 134

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 135

```text
    driver = Mock()
```

Set `driver` from `Mock()`. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 136

```text
    driver.__enter__ = Mock(return_value=driver)
```

Set `driver.__enter__` from `Mock(return_value=driver)`. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 137

```text
    driver.__exit__ = Mock(return_value=False)
```

Set `driver.__exit__` from `Mock(return_value=False)`. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 138

```text
    factory = Mock(side_effect=[QueryError("safe connection failure"), driver])
```

Set `factory` from `Mock(side_effect=&#91;QueryError("safe connection failure"), driver&#93;)`. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 139

```text
    monkeypatch.setattr("ai_fabric.api.FabricClient", factory)
```

Evaluate `monkeypatch.setattr("ai_fabric.api.FabricClient", factory)` for its documented operation or side effect. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 140

```text
    token = "synthetic-recovery-test-token"
```

Set `token` from `"synthetic-recovery-test-token"`. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 141

```text
    headers = {"Authorization": "Bearer " + token}
```

Set `headers` from `{"Authorization": "Bearer " + token}`. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 142

```text
    app = create_app(FabricConfig(max_concurrency=1), tokens={token: "demo"})
```

Set `app` from `create_app(FabricConfig(max_concurrency=1), tokens={token: "demo"})`. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 143

```text
    with TestClient(app) as http:
```

Enter resource context `TestClient(app)` and run its cleanup on exit. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 144

```text
        assert http.get("/ready", headers=headers).status_code == 503
```

Require `http.get("/ready", headers=headers).status_code == 503`; a false result fails this assertion. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 145

```text
        assert http.get("/ready", headers=headers).status_code == 200
```

Require `http.get("/ready", headers=headers).status_code == 200`; a false result fails this assertion. Within `test_http_capacity_recovers_after_constructor_failure`.

### Line 146

```text
    assert factory.call_count == 2
```

Require `factory.call_count == 2`; a false result fails this assertion. Within `test_http_capacity_recovers_after_constructor_failure`.
