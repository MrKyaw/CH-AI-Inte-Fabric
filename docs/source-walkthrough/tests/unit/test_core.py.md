# `tests/unit/test_core.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `f92d582dba037f02dd2cf2116a32ccf742e43dabd719da3e5fe9fc2e33e56928` · 378 source lines.

[Source](../../../../tests/unit/test_core.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Unit contracts cover batching, error classification, validation and bounded async IO."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import asyncio
```

Load dependencies: `asyncio`. At module initialization.

### Line 4

```text
import threading
```

Load dependencies: `threading`. At module initialization.

### Line 5

```text
from datetime import UTC, datetime, timedelta
```

Import `UTC, datetime, timedelta` from `datetime`. At module initialization.

### Line 6

```text
from types import SimpleNamespace
```

Import `SimpleNamespace` from `types`. At module initialization.

### Line 7

```text
from unittest.mock import Mock
```

Import `Mock` from `unittest.mock`. At module initialization.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text
import numpy as np
```

Load dependencies: `numpy`. At module initialization.

### Line 10

```text
import pandas as pd
```

Load dependencies: `pandas`. At module initialization.

### Line 11

```text
import pyarrow as pa
```

Load dependencies: `pyarrow`. At module initialization.

### Line 12

```text
import pytest
```

Load dependencies: `pytest`. At module initialization.

### Line 13

```text
from pydantic import SecretStr, ValidationError
```

Import `SecretStr, ValidationError` from `pydantic`. At module initialization.

### Line 14

```text

```

Separate logical steps without changing execution.

### Line 15

```text
from ai_fabric import (
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 16

```text
    AmbiguousWriteError,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 17

```text
    AsyncFabricClient,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 18

```text
    ClosedError,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 19

```text
    Document,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 20

```text
    FabricClient,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 21

```text
    FabricConfig,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 22

```text
    FeatureEvent,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 23

```text
    QueryError,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 24

```text
    QueueFullError,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 25

```text
    TenantError,
```

Import `AmbiguousWriteError, AsyncFabricClient, ClosedError, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, QueueFullError, TenantError` from `ai_fabric`. At module initialization.

### Line 26

```text
)
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 27

```text
from ai_fabric.config import identifier
```

Import `identifier` from `ai_fabric.config`. At module initialization.

### Line 28

```text
from ai_fabric.schema import statements
```

Import `statements` from `ai_fabric.schema`. At module initialization.

### Line 29

```text
from ai_fabric.types import QueryResult
```

Import `QueryResult` from `ai_fabric.types`. At module initialization.

### Line 30

```text

```

Separate logical steps without changing execution.

### Line 31

```text

```

Separate logical steps without changing execution.

### Line 32

```text
@pytest.fixture
```

Complete Python expression syntax used by the surrounding operation.

### Line 33

```text
def transport() -> Mock:
```

Define `transport()` with return type `Mock`.

### Line 34

```text
    driver = Mock()
```

Set `driver` from `Mock()`. Within `transport`.

### Line 35

```text
    driver.query.return_value = SimpleNamespace(column_names=["answer"], result_rows=[[42]])
```

Set `driver.query.return_value` from `SimpleNamespace(column_names=&#91;"answer"&#93;, result_rows=&#91;&#91;42&#93;&#93;)`. Within `transport`.

### Line 36

```text
    return driver
```

Return `driver` to the caller. Within `transport`.

### Line 37

```text

```

Separate logical steps without changing execution.

### Line 38

```text

```

Separate logical steps without changing execution.

### Line 39

```text
@pytest.fixture
```

Complete Python expression syntax used by the surrounding operation.

### Line 40

```text
def fake(transport: Mock) -> FabricClient:
```

Define `fake(transport: Mock)` with return type `FabricClient`.

### Line 41

```text
    return FabricClient(
```

Return `FabricClient(         FabricConfig(dimensions=3, model_version="test", batch_size=2), transport=transport     )` to the caller. Within `fake`.

### Line 42

```text
        FabricConfig(dimensions=3, model_version="test", batch_size=2), transport=transport
```

Return `FabricClient(         FabricConfig(dimensions=3, model_version="test", batch_size=2), transport=transport     )` to the caller. Within `fake`.

### Line 43

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `fake`.

### Line 44

```text

```

Separate logical steps without changing execution.

### Line 45

```text

```

Separate logical steps without changing execution.

### Line 46

```text
def document(**updates: object) -> Document:
```

Define `document(**updates: object)` with return type `Document`.

### Line 47

```text
    values = {
```

Set `values` from `{         "tenant_id": "demo",         "document_id": "d1",         "text": "Synthetic sample",         "embedding": &#91;1, 0, 0&#93;,         "model_version": "test",     }`. Within `document`.

### Line 48

```text
        "tenant_id": "demo",
```

Set `values` from `{         "tenant_id": "demo",         "document_id": "d1",         "text": "Synthetic sample",         "embedding": &#91;1, 0, 0&#93;,         "model_version": "test",     }`. Within `document`.

### Line 49

```text
        "document_id": "d1",
```

Set `values` from `{         "tenant_id": "demo",         "document_id": "d1",         "text": "Synthetic sample",         "embedding": &#91;1, 0, 0&#93;,         "model_version": "test",     }`. Within `document`.

### Line 50

```text
        "text": "Synthetic sample",
```

Set `values` from `{         "tenant_id": "demo",         "document_id": "d1",         "text": "Synthetic sample",         "embedding": &#91;1, 0, 0&#93;,         "model_version": "test",     }`. Within `document`.

### Line 51

```text
        "embedding": [1, 0, 0],
```

Set `values` from `{         "tenant_id": "demo",         "document_id": "d1",         "text": "Synthetic sample",         "embedding": &#91;1, 0, 0&#93;,         "model_version": "test",     }`. Within `document`.

### Line 52

```text
        "model_version": "test",
```

Set `values` from `{         "tenant_id": "demo",         "document_id": "d1",         "text": "Synthetic sample",         "embedding": &#91;1, 0, 0&#93;,         "model_version": "test",     }`. Within `document`.

### Line 53

```text
    }
```

Close the multi-line expression for the surrounding statement. Within `document`.

### Line 54

```text
    return Document.model_validate(values | updates)
```

Return `Document.model_validate(values | updates)` to the caller. Within `document`.

### Line 55

```text

```

Separate logical steps without changing execution.

### Line 56

```text

```

Separate logical steps without changing execution.

### Line 57

```text
def test_config_bounds_tls_redaction_and_environment(monkeypatch: pytest.MonkeyPatch) -> None:
```

Define `test_config_bounds_tls_redaction_and_environment(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 58

```text
    secret = "synthetic-test-only-password"
```

Set `secret` from `"synthetic-test-only-password"`. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 59

```text
    config = FabricConfig(password=SecretStr(secret))
```

Set `config` from `FabricConfig(password=SecretStr(secret))`. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 60

```text
    assert secret not in str(config)
```

Require `secret not in str(config)`; a false result fails this assertion. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 61

```text
    assert secret not in config.model_dump_json()
```

Require `secret not in config.model_dump_json()`; a false result fails this assertion. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 62

```text
    for values in (
```

Process each `values` from `(         {"database": "db;DROP TABLE data"},         {"max_concurrency": 0},         {"queue_capacity": 0},         {"batch_size": 0},         {"dimensions": 0},         {"host": "external.example", "secure": False},     )`. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 63

```text
        {"database": "db;DROP TABLE data"},
```

Process each `values` from `(         {"database": "db;DROP TABLE data"},         {"max_concurrency": 0},         {"queue_capacity": 0},         {"batch_size": 0},         {"dimensions": 0},         {"host": "external.example", "secure": False},     )`. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 64

```text
        {"max_concurrency": 0},
```

Process each `values` from `(         {"database": "db;DROP TABLE data"},         {"max_concurrency": 0},         {"queue_capacity": 0},         {"batch_size": 0},         {"dimensions": 0},         {"host": "external.example", "secure": False},     )`. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 65

```text
        {"queue_capacity": 0},
```

Process each `values` from `(         {"database": "db;DROP TABLE data"},         {"max_concurrency": 0},         {"queue_capacity": 0},         {"batch_size": 0},         {"dimensions": 0},         {"host": "external.example", "secure": False},     )`. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 66

```text
        {"batch_size": 0},
```

Process each `values` from `(         {"database": "db;DROP TABLE data"},         {"max_concurrency": 0},         {"queue_capacity": 0},         {"batch_size": 0},         {"dimensions": 0},         {"host": "external.example", "secure": False},     )`. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 67

```text
        {"dimensions": 0},
```

Process each `values` from `(         {"database": "db;DROP TABLE data"},         {"max_concurrency": 0},         {"queue_capacity": 0},         {"batch_size": 0},         {"dimensions": 0},         {"host": "external.example", "secure": False},     )`. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 68

```text
        {"host": "external.example", "secure": False},
```

Process each `values` from `(         {"database": "db;DROP TABLE data"},         {"max_concurrency": 0},         {"queue_capacity": 0},         {"batch_size": 0},         {"dimensions": 0},         {"host": "external.example", "secure": False},     )`. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 69

```text
    ):
```

Close the multi-line expression for the surrounding statement. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 70

```text
        with pytest.raises(ValidationError):
```

Enter resource context `pytest.raises(ValidationError)` and run its cleanup on exit. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 71

```text
            FabricConfig.model_validate(values)
```

Evaluate `FabricConfig.model_validate(values)` for its documented operation or side effect. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 72

```text
    assert FabricConfig(host="external.example", secure=True).secure
```

Require `FabricConfig(host="external.example", secure=True).secure`; a false result fails this assertion. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 73

```text
    monkeypatch.setenv("FABRIC_DIMENSIONS", "3")
```

Evaluate `monkeypatch.setenv("FABRIC_DIMENSIONS", "3")` for its documented operation or side effect. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 74

```text
    monkeypatch.setenv("FABRIC_SECURE", "true")
```

Evaluate `monkeypatch.setenv("FABRIC_SECURE", "true")` for its documented operation or side effect. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 75

```text
    assert FabricConfig.from_env().dimensions == 3
```

Require `FabricConfig.from_env().dimensions == 3`; a false result fails this assertion. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 76

```text
    assert FabricConfig.from_env().secure
```

Require `FabricConfig.from_env().secure`; a false result fails this assertion. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 77

```text
    assert identifier("safe_123") == "safe_123"
```

Require `identifier("safe_123") == "safe_123"`; a false result fails this assertion. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 78

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 79

```text
        identifier("a.b")
```

Evaluate `identifier("a.b")` for its documented operation or side effect. Within `test_config_bounds_tls_redaction_and_environment`.

### Line 80

```text

```

Separate logical steps without changing execution.

### Line 81

```text

```

Separate logical steps without changing execution.

### Line 82

```text
def test_query_parameters_and_close(fake: FabricClient, transport: Mock) -> None:
```

Define `test_query_parameters_and_close(fake: FabricClient, transport: Mock)` with return type `None`.

### Line 83

```text
    with fake as scoped:
```

Enter resource context `fake` and run its cleanup on exit. Within `test_query_parameters_and_close`.

### Line 84

```text
        result = scoped.query("SELECT {value:UInt64}", {"value": 42})
```

Set `result` from `scoped.query("SELECT {value:UInt64}", {"value": 42})`. Within `test_query_parameters_and_close`.

### Line 85

```text
    assert result.dictionaries() == [{"answer": 42}]
```

Require `result.dictionaries() == &#91;{"answer": 42}&#93;`; a false result fails this assertion. Within `test_query_parameters_and_close`.

### Line 86

```text
    assert result.query_id
```

Require `result.query_id`; a false result fails this assertion. Within `test_query_parameters_and_close`.

### Line 87

```text
    assert transport.query.call_args.kwargs["parameters"] == {"value": 42}
```

Require `transport.query.call_args.kwargs&#91;"parameters"&#93; == {"value": 42}`; a false result fails this assertion. Within `test_query_parameters_and_close`.

### Line 88

```text
    fake.close()
```

Evaluate `fake.close()` for its documented operation or side effect. Within `test_query_parameters_and_close`.

### Line 89

```text
    transport.close.assert_called_once()
```

Evaluate `transport.close.assert_called_once()` for its documented operation or side effect. Within `test_query_parameters_and_close`.

### Line 90

```text
    with pytest.raises(ClosedError):
```

Enter resource context `pytest.raises(ClosedError)` and run its cleanup on exit. Within `test_query_parameters_and_close`.

### Line 91

```text
        fake.query("SELECT 1")
```

Evaluate `fake.query("SELECT 1")` for its documented operation or side effect. Within `test_query_parameters_and_close`.

### Line 92

```text
    with pytest.raises(ClosedError):
```

Enter resource context `pytest.raises(ClosedError)` and run its cleanup on exit. Within `test_query_parameters_and_close`.

### Line 93

```text
        fake.__enter__()
```

Evaluate `fake.__enter__()` for its documented operation or side effect. Within `test_query_parameters_and_close`.

### Line 94

```text
    with pytest.raises(ClosedError):
```

Enter resource context `pytest.raises(ClosedError)` and run its cleanup on exit. Within `test_query_parameters_and_close`.

### Line 95

```text
        fake.insert_rows("data", [], column_names=["x"])
```

Evaluate `fake.insert_rows("data", &#91;&#93;, column_names=&#91;"x"&#93;)` for its documented operation or side effect. Within `test_query_parameters_and_close`.

### Line 96

```text
    with pytest.raises(ClosedError):
```

Enter resource context `pytest.raises(ClosedError)` and run its cleanup on exit. Within `test_query_parameters_and_close`.

### Line 97

```text
        fake.command("CREATE TABLE x")
```

Evaluate `fake.command("CREATE TABLE x")` for its documented operation or side effect. Within `test_query_parameters_and_close`.

### Line 98

```text

```

Separate logical steps without changing execution.

### Line 99

```text

```

Separate logical steps without changing execution.

### Line 100

```text
def test_query_retry_only_transient_reads(
```

Define `test_query_retry_only_transient_reads(fake: FabricClient, transport: Mock, monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 101

```text
    fake: FabricClient, transport: Mock, monkeypatch: pytest.MonkeyPatch
```

Define `test_query_retry_only_transient_reads(fake: FabricClient, transport: Mock, monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 102

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_query_retry_only_transient_reads`.

### Line 103

```text
    monkeypatch.setattr("ai_fabric.client.time.sleep", lambda _: None)
```

Evaluate `monkeypatch.setattr("ai_fabric.client.time.sleep", lambda _: None)` for its documented operation or side effect. Within `test_query_retry_only_transient_reads`.

### Line 104

```text
    result = transport.query.return_value
```

Set `result` from `transport.query.return_value`. Within `test_query_retry_only_transient_reads`.

### Line 105

```text
    transport.query.side_effect = [ConnectionError("private upstream detail"), result]
```

Set `transport.query.side_effect` from `&#91;ConnectionError("private upstream detail"), result&#93;`. Within `test_query_retry_only_transient_reads`.

### Line 106

```text
    assert fake.query("SELECT 42").rows == ((42,),)
```

Require `fake.query("SELECT 42").rows == ((42,),)`; a false result fails this assertion. Within `test_query_retry_only_transient_reads`.

### Line 107

```text
    assert transport.query.call_count == 2
```

Require `transport.query.call_count == 2`; a false result fails this assertion. Within `test_query_retry_only_transient_reads`.

### Line 108

```text
    transport.query.reset_mock()
```

Evaluate `transport.query.reset_mock()` for its documented operation or side effect. Within `test_query_retry_only_transient_reads`.

### Line 109

```text
    transport.query.side_effect = ValueError("private upstream detail")
```

Set `transport.query.side_effect` from `ValueError("private upstream detail")`. Within `test_query_retry_only_transient_reads`.

### Line 110

```text
    with pytest.raises(QueryError) as failure:
```

Enter resource context `pytest.raises(QueryError)` and run its cleanup on exit. Within `test_query_retry_only_transient_reads`.

### Line 111

```text
        fake.query("SELECT 42")
```

Evaluate `fake.query("SELECT 42")` for its documented operation or side effect. Within `test_query_retry_only_transient_reads`.

### Line 112

```text
    assert "private upstream detail" not in str(failure.value)
```

Require `"private upstream detail" not in str(failure.value)`; a false result fails this assertion. Within `test_query_retry_only_transient_reads`.

### Line 113

```text
    assert failure.value.query_id
```

Require `failure.value.query_id`; a false result fails this assertion. Within `test_query_retry_only_transient_reads`.

### Line 114

```text
    assert transport.query.call_count == 1
```

Require `transport.query.call_count == 1`; a false result fails this assertion. Within `test_query_retry_only_transient_reads`.

### Line 115

```text
    transport.query.reset_mock()
```

Evaluate `transport.query.reset_mock()` for its documented operation or side effect. Within `test_query_retry_only_transient_reads`.

### Line 116

```text
    transport.query.side_effect = TimeoutError("private upstream detail")
```

Set `transport.query.side_effect` from `TimeoutError("private upstream detail")`. Within `test_query_retry_only_transient_reads`.

### Line 117

```text
    with pytest.raises(QueryError, match="deadline"):
```

Enter resource context `pytest.raises(QueryError, match="deadline")` and run its cleanup on exit. Within `test_query_retry_only_transient_reads`.

### Line 118

```text
        fake.query("SELECT 42")
```

Evaluate `fake.query("SELECT 42")` for its documented operation or side effect. Within `test_query_retry_only_transient_reads`.

### Line 119

```text
    assert transport.query.call_count == fake.config.read_retries + 1
```

Require `transport.query.call_count == fake.config.read_retries + 1`; a false result fails this assertion. Within `test_query_retry_only_transient_reads`.

### Line 120

```text
    with pytest.raises(ValueError, match="read statements"):
```

Enter resource context `pytest.raises(ValueError, match="read statements")` and run its cleanup on exit. Within `test_query_retry_only_transient_reads`.

### Line 121

```text
        fake.query("INSERT INTO data VALUES (1)")
```

Evaluate `fake.query("INSERT INTO data VALUES (1)")` for its documented operation or side effect. Within `test_query_retry_only_transient_reads`.

### Line 122

```text

```

Separate logical steps without changing execution.

### Line 123

```text

```

Separate logical steps without changing execution.

### Line 124

```text
def test_connection_failure_redacts_driver_error(monkeypatch: pytest.MonkeyPatch) -> None:
```

Define `test_connection_failure_redacts_driver_error(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 125

```text
    monkeypatch.setattr(
```

Evaluate `monkeypatch.setattr(         "ai_fabric.client.clickhouse_connect.get_client",         Mock(side_effect=RuntimeError("private credential in driver error")),     )` for its documented operation or side effect. Within `test_connection_failure_redacts_driver_error`.

### Line 126

```text
        "ai_fabric.client.clickhouse_connect.get_client",
```

Evaluate `monkeypatch.setattr(         "ai_fabric.client.clickhouse_connect.get_client",         Mock(side_effect=RuntimeError("private credential in driver error")),     )` for its documented operation or side effect. Within `test_connection_failure_redacts_driver_error`.

### Line 127

```text
        Mock(side_effect=RuntimeError("private credential in driver error")),
```

Evaluate `monkeypatch.setattr(         "ai_fabric.client.clickhouse_connect.get_client",         Mock(side_effect=RuntimeError("private credential in driver error")),     )` for its documented operation or side effect. Within `test_connection_failure_redacts_driver_error`.

### Line 128

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_connection_failure_redacts_driver_error`.

### Line 129

```text
    with pytest.raises(QueryError) as failure:
```

Enter resource context `pytest.raises(QueryError)` and run its cleanup on exit. Within `test_connection_failure_redacts_driver_error`.

### Line 130

```text
        FabricClient(FabricConfig())
```

Evaluate `FabricClient(FabricConfig())` for its documented operation or side effect. Within `test_connection_failure_redacts_driver_error`.

### Line 131

```text
    assert str(failure.value) == "database connection failed"
```

Require `str(failure.value) == "database connection failed"`; a false result fails this assertion. Within `test_connection_failure_redacts_driver_error`.

### Line 132

```text

```

Separate logical steps without changing execution.

### Line 133

```text

```

Separate logical steps without changing execution.

### Line 134

```text
def test_deadline_stops_retry(transport: Mock, monkeypatch: pytest.MonkeyPatch) -> None:
```

Define `test_deadline_stops_retry(transport: Mock, monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 135

```text
    fake = FabricClient(FabricConfig(timeout=1), transport=transport)
```

Set `fake` from `FabricClient(FabricConfig(timeout=1), transport=transport)`. Within `test_deadline_stops_retry`.

### Line 136

```text
    transport.query.side_effect = TimeoutError("upstream detail")
```

Set `transport.query.side_effect` from `TimeoutError("upstream detail")`. Within `test_deadline_stops_retry`.

### Line 137

```text
    times = iter([0.0, 0.0, 2.0])
```

Set `times` from `iter(&#91;0.0, 0.0, 2.0&#93;)`. Within `test_deadline_stops_retry`.

### Line 138

```text
    monkeypatch.setattr("ai_fabric.client.time.monotonic", lambda: next(times, 2.0))
```

Evaluate `monkeypatch.setattr("ai_fabric.client.time.monotonic", lambda: next(times, 2.0))` for its documented operation or side effect. Within `test_deadline_stops_retry`.

### Line 139

```text
    with pytest.raises(QueryError):
```

Enter resource context `pytest.raises(QueryError)` and run its cleanup on exit. Within `test_deadline_stops_retry`.

### Line 140

```text
        fake.query("SELECT 1")
```

Evaluate `fake.query("SELECT 1")` for its documented operation or side effect. Within `test_deadline_stops_retry`.

### Line 141

```text
    assert transport.query.call_count == 1
```

Require `transport.query.call_count == 1`; a false result fails this assertion. Within `test_deadline_stops_retry`.

### Line 142

```text

```

Separate logical steps without changing execution.

### Line 143

```text

```

Separate logical steps without changing execution.

### Line 144

```text
def test_bounded_streaming_batches_and_partial_failure(fake: FabricClient, transport: Mock) -> None:
```

Define `test_bounded_streaming_batches_and_partial_failure(fake: FabricClient, transport: Mock)` with return type `None`.

### Line 145

```text
    seen: list[list[list[int]]] = []
```

Declare `seen` as `list&#91;list&#91;list&#91;int&#93;&#93;&#93;` with `&#91;&#93;`. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 146

```text
    transport.insert.side_effect = lambda table, batch, **kw: seen.append(
```

Set `transport.insert.side_effect` from `lambda table, batch, **kw: seen.append(         &#91;list(row) for row in batch&#93;     )`. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 147

```text
        [list(row) for row in batch]
```

Set `transport.insert.side_effect` from `lambda table, batch, **kw: seen.append(         &#91;list(row) for row in batch&#93;     )`. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 148

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 149

```text
    receipt = fake.insert_rows("data", ([i] for i in range(5)), column_names=["n"])
```

Set `receipt` from `fake.insert_rows("data", (&#91;i&#93; for i in range(5)), column_names=&#91;"n"&#93;)`. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 150

```text
    assert seen == [[[0], [1]], [[2], [3]], [[4]]]
```

Require `seen == &#91;&#91;&#91;0&#93;, &#91;1&#93;&#93;, &#91;&#91;2&#93;, &#91;3&#93;&#93;, &#91;&#91;4&#93;&#93;&#93;`; a false result fails this assertion. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 151

```text
    assert receipt.rows == 5 and receipt.batches == 3
```

Require `receipt.rows == 5 and receipt.batches == 3`; a false result fails this assertion. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 152

```text
    assert len(set(receipt.query_ids)) == 3
```

Require `len(set(receipt.query_ids)) == 3`; a false result fails this assertion. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 153

```text
    assert fake.insert_rows("data", [], column_names=["n"]).rows == 0
```

Require `fake.insert_rows("data", &#91;&#93;, column_names=&#91;"n"&#93;).rows == 0`; a false result fails this assertion. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 154

```text
    transport.insert.side_effect = [None, TimeoutError("private payload")]
```

Set `transport.insert.side_effect` from `&#91;None, TimeoutError("private payload")&#93;`. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 155

```text
    transport.insert.reset_mock()
```

Evaluate `transport.insert.reset_mock()` for its documented operation or side effect. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 156

```text
    with pytest.raises(AmbiguousWriteError, match="2 earlier rows acknowledged") as failure:
```

Enter resource context `pytest.raises(AmbiguousWriteError, match="2 earlier rows acknowledged")` and run its cleanup on exit. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 157

```text
        fake.insert_rows("data", [[1], [2], [3], [4]], column_names=["n"])
```

Evaluate `fake.insert_rows("data", &#91;&#91;1&#93;, &#91;2&#93;, &#91;3&#93;, &#91;4&#93;&#93;, column_names=&#91;"n"&#93;)` for its documented operation or side effect. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 158

```text
    assert "private payload" not in str(failure.value)
```

Require `"private payload" not in str(failure.value)`; a false result fails this assertion. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 159

```text
    assert transport.insert.call_count == 2
```

Require `transport.insert.call_count == 2`; a false result fails this assertion. Within `test_bounded_streaming_batches_and_partial_failure`.

### Line 160

```text

```

Separate logical steps without changing execution.

### Line 161

```text

```

Separate logical steps without changing execution.

### Line 162

```text
@pytest.mark.parametrize(
```

Complete Python expression syntax used by the surrounding operation.

### Line 163

```text
    "table,columns,rows",
```

Complete Python expression syntax used by the surrounding operation.

### Line 164

```text
    [
```

Complete Python expression syntax used by the surrounding operation.

### Line 165

```text
        ("data;DROP", ["x"], [[1]]),
```

Complete Python expression syntax used by the surrounding operation.

### Line 166

```text
        ("data", ["x bad"], [[1]]),
```

Complete Python expression syntax used by the surrounding operation.

### Line 167

```text
        ("data", [], []),
```

Complete Python expression syntax used by the surrounding operation.

### Line 168

```text
        ("data", ["x"], [[1, 2]]),
```

Complete Python expression syntax used by the surrounding operation.

### Line 169

```text
    ],
```

Complete Python expression syntax used by the surrounding operation.

### Line 170

```text
)
```

Complete Python expression syntax used by the surrounding operation.

### Line 171

```text
def test_insert_boundary_validation(
```

Define `test_insert_boundary_validation(fake: FabricClient, table: str, columns: list&#91;str&#93;, rows: list&#91;list&#91;int&#93;&#93;)` with return type `None`.

### Line 172

```text
    fake: FabricClient, table: str, columns: list[str], rows: list[list[int]]
```

Define `test_insert_boundary_validation(fake: FabricClient, table: str, columns: list&#91;str&#93;, rows: list&#91;list&#91;int&#93;&#93;)` with return type `None`.

### Line 173

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_insert_boundary_validation`.

### Line 174

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_insert_boundary_validation`.

### Line 175

```text
        fake.insert_rows(table, rows, column_names=columns)
```

Evaluate `fake.insert_rows(table, rows, column_names=columns)` for its documented operation or side effect. Within `test_insert_boundary_validation`.

### Line 176

```text

```

Separate logical steps without changing execution.

### Line 177

```text

```

Separate logical steps without changing execution.

### Line 178

```text
def test_command_ambiguity_and_schema(fake: FabricClient, transport: Mock) -> None:
```

Define `test_command_ambiguity_and_schema(fake: FabricClient, transport: Mock)` with return type `None`.

### Line 179

```text
    fake.initialize_schema()
```

Evaluate `fake.initialize_schema()` for its documented operation or side effect. Within `test_command_ambiguity_and_schema`.

### Line 180

```text
    assert transport.command.call_count == 3
```

Require `transport.command.call_count == 3`; a false result fails this assertion. Within `test_command_ambiguity_and_schema`.

### Line 181

```text
    transport.command.reset_mock()
```

Evaluate `transport.command.reset_mock()` for its documented operation or side effect. Within `test_command_ambiguity_and_schema`.

### Line 182

```text
    transport.command.side_effect = ConnectionError("private admin credential")
```

Set `transport.command.side_effect` from `ConnectionError("private admin credential")`. Within `test_command_ambiguity_and_schema`.

### Line 183

```text
    with pytest.raises(AmbiguousWriteError) as failure:
```

Enter resource context `pytest.raises(AmbiguousWriteError)` and run its cleanup on exit. Within `test_command_ambiguity_and_schema`.

### Line 184

```text
        fake.command("CREATE TABLE test")
```

Evaluate `fake.command("CREATE TABLE test")` for its documented operation or side effect. Within `test_command_ambiguity_and_schema`.

### Line 185

```text
    assert "private" not in str(failure.value)
```

Require `"private" not in str(failure.value)`; a false result fails this assertion. Within `test_command_ambiguity_and_schema`.

### Line 186

```text
    transport.command.assert_called_once()
```

Evaluate `transport.command.assert_called_once()` for its documented operation or side effect. Within `test_command_ambiguity_and_schema`.

### Line 187

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_command_ambiguity_and_schema`.

### Line 188

```text
        statements("bad;sql")
```

Evaluate `statements("bad;sql")` for its documented operation or side effect. Within `test_command_ambiguity_and_schema`.

### Line 189

```text

```

Separate logical steps without changing execution.

### Line 190

```text

```

Separate logical steps without changing execution.

### Line 191

```text
def test_conversion_preserves_nulls(fake: FabricClient, transport: Mock) -> None:
```

Define `test_conversion_preserves_nulls(fake: FabricClient, transport: Mock)` with return type `None`.

### Line 192

```text
    batches = []
```

Set `batches` from `&#91;&#93;`. Within `test_conversion_preserves_nulls`.

### Line 193

```text
    transport.insert.side_effect = lambda table, batch, **kw: batches.extend(
```

Set `transport.insert.side_effect` from `lambda table, batch, **kw: batches.extend(         &#91;list(r) for r in batch&#93;     )`. Within `test_conversion_preserves_nulls`.

### Line 194

```text
        [list(r) for r in batch]
```

Set `transport.insert.side_effect` from `lambda table, batch, **kw: batches.extend(         &#91;list(r) for r in batch&#93;     )`. Within `test_conversion_preserves_nulls`.

### Line 195

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_conversion_preserves_nulls`.

### Line 196

```text
    fake.insert_dataframe("data", pd.DataFrame({"x": [1.0, None], "t": [pd.NaT, pd.NaT]}))
```

Evaluate `fake.insert_dataframe("data", pd.DataFrame({"x": &#91;1.0, None&#93;, "t": &#91;pd.NaT, pd.NaT&#93;}))` for its documented operation or side effect. Within `test_conversion_preserves_nulls`.

### Line 197

```text
    assert batches == [[1.0, None], [None, None]]
```

Require `batches == &#91;&#91;1.0, None&#93;, &#91;None, None&#93;&#93;`; a false result fails this assertion. Within `test_conversion_preserves_nulls`.

### Line 198

```text
    batches.clear()
```

Evaluate `batches.clear()` for its documented operation or side effect. Within `test_conversion_preserves_nulls`.

### Line 199

```text
    fake.insert_numpy("data", np.array([[1, 2], [3, 4]]), column_names=["a", "b"])
```

Evaluate `fake.insert_numpy("data", np.array(&#91;&#91;1, 2&#93;, &#91;3, 4&#93;&#93;), column_names=&#91;"a", "b"&#93;)` for its documented operation or side effect. Within `test_conversion_preserves_nulls`.

### Line 200

```text
    assert batches == [[1, 2], [3, 4]]
```

Require `batches == &#91;&#91;1, 2&#93;, &#91;3, 4&#93;&#93;`; a false result fails this assertion. Within `test_conversion_preserves_nulls`.

### Line 201

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_conversion_preserves_nulls`.

### Line 202

```text
        fake.insert_numpy("data", np.array([1, 2]), column_names=["a"])
```

Evaluate `fake.insert_numpy("data", np.array(&#91;1, 2&#93;), column_names=&#91;"a"&#93;)` for its documented operation or side effect. Within `test_conversion_preserves_nulls`.

### Line 203

```text
    batches.clear()
```

Evaluate `batches.clear()` for its documented operation or side effect. Within `test_conversion_preserves_nulls`.

### Line 204

```text
    fake.insert_arrow("data", pa.table({"n": [1, None], "v": [[1, 2], None]}))
```

Evaluate `fake.insert_arrow("data", pa.table({"n": &#91;1, None&#93;, "v": &#91;&#91;1, 2&#93;, None&#93;}))` for its documented operation or side effect. Within `test_conversion_preserves_nulls`.

### Line 205

```text
    assert batches == [[1, [1, 2]], [None, None]]
```

Require `batches == &#91;&#91;1, &#91;1, 2&#93;&#93;, &#91;None, None&#93;&#93;`; a false result fails this assertion. Within `test_conversion_preserves_nulls`.

### Line 206

```text

```

Separate logical steps without changing execution.

### Line 207

```text

```

Separate logical steps without changing execution.

### Line 208

```text
def test_scope_model_and_vector_guards(fake: FabricClient, transport: Mock) -> None:
```

Define `test_scope_model_and_vector_guards(fake: FabricClient, transport: Mock)` with return type `None`.

### Line 209

```text
    for vector in ([0, 0, 0], [float("inf"), 0, 1], [float("nan"), 1, 0]):
```

Process each `vector` from `(&#91;0, 0, 0&#93;, &#91;float("inf"), 0, 1&#93;, &#91;float("nan"), 1, 0&#93;)`. Within `test_scope_model_and_vector_guards`.

### Line 210

```text
        with pytest.raises(ValidationError):
```

Enter resource context `pytest.raises(ValidationError)` and run its cleanup on exit. Within `test_scope_model_and_vector_guards`.

### Line 211

```text
            document(embedding=vector)
```

Evaluate `document(embedding=vector)` for its documented operation or side effect. Within `test_scope_model_and_vector_guards`.

### Line 212

```text
        with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_scope_model_and_vector_guards`.

### Line 213

```text
            fake.search_vectors(vector)
```

Evaluate `fake.search_vectors(vector)` for its documented operation or side effect. Within `test_scope_model_and_vector_guards`.

### Line 214

```text
    with pytest.raises(ValueError, match="dimension"):
```

Enter resource context `pytest.raises(ValueError, match="dimension")` and run its cleanup on exit. Within `test_scope_model_and_vector_guards`.

### Line 215

```text
        fake.insert_documents([document(embedding=[1, 0])])
```

Evaluate `fake.insert_documents(&#91;document(embedding=&#91;1, 0&#93;)&#93;)` for its documented operation or side effect. Within `test_scope_model_and_vector_guards`.

### Line 216

```text
    with pytest.raises(TenantError):
```

Enter resource context `pytest.raises(TenantError)` and run its cleanup on exit. Within `test_scope_model_and_vector_guards`.

### Line 217

```text
        fake.insert_documents([document(tenant_id="other")])
```

Evaluate `fake.insert_documents(&#91;document(tenant_id="other")&#93;)` for its documented operation or side effect. Within `test_scope_model_and_vector_guards`.

### Line 218

```text
    with pytest.raises(ValueError, match="model"):
```

Enter resource context `pytest.raises(ValueError, match="model")` and run its cleanup on exit. Within `test_scope_model_and_vector_guards`.

### Line 219

```text
        fake.insert_documents([document(model_version="other")])
```

Evaluate `fake.insert_documents(&#91;document(model_version="other")&#93;)` for its documented operation or side effect. Within `test_scope_model_and_vector_guards`.

### Line 220

```text
    for k in (0, 101):
```

Process each `k` from `(0, 101)`. Within `test_scope_model_and_vector_guards`.

### Line 221

```text
        with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_scope_model_and_vector_guards`.

### Line 222

```text
            fake.search_vectors([1, 0, 0], k=k)
```

Evaluate `fake.search_vectors(&#91;1, 0, 0&#93;, k=k)` for its documented operation or side effect. Within `test_scope_model_and_vector_guards`.

### Line 223

```text
    transport.query.return_value = SimpleNamespace(column_names=[], result_rows=[])
```

Set `transport.query.return_value` from `SimpleNamespace(column_names=&#91;&#93;, result_rows=&#91;&#93;)`. Within `test_scope_model_and_vector_guards`.

### Line 224

```text
    assert fake.search_vectors([1, 0, 0], metadata={"x' OR 1=1": "secret-value"}) == []
```

Require `fake.search_vectors(&#91;1, 0, 0&#93;, metadata={"x' OR 1=1": "secret-value"}) == &#91;&#93;`; a false result fails this assertion. Within `test_scope_model_and_vector_guards`.

### Line 225

```text
    call = transport.query.call_args
```

Set `call` from `transport.query.call_args`. Within `test_scope_model_and_vector_guards`.

### Line 226

```text
    assert "secret-value" not in call.args[0]
```

Require `"secret-value" not in call.args&#91;0&#93;`; a false result fails this assertion. Within `test_scope_model_and_vector_guards`.

### Line 227

```text
    assert call.kwargs["parameters"]["tenant"] == "demo"
```

Require `call.kwargs&#91;"parameters"&#93;&#91;"tenant"&#93; == "demo"`; a false result fails this assertion. Within `test_scope_model_and_vector_guards`.

### Line 228

```text
    assert call.kwargs["parameters"]["key0"] == "x' OR 1=1"
```

Require `call.kwargs&#91;"parameters"&#93;&#91;"key0"&#93; == "x' OR 1=1"`; a false result fails this assertion. Within `test_scope_model_and_vector_guards`.

### Line 229

```text
    fake.delete_documents([])
```

Evaluate `fake.delete_documents(&#91;&#93;)` for its documented operation or side effect. Within `test_scope_model_and_vector_guards`.

### Line 230

```text
    transport.command.assert_not_called()
```

Evaluate `transport.command.assert_not_called()` for its documented operation or side effect. Within `test_scope_model_and_vector_guards`.

### Line 231

```text
    fake.delete_documents(["d1"])
```

Evaluate `fake.delete_documents(&#91;"d1"&#93;)` for its documented operation or side effect. Within `test_scope_model_and_vector_guards`.

### Line 232

```text
    assert transport.command.call_args.kwargs["parameters"]["tenant"] == "demo"
```

Require `transport.command.call_args.kwargs&#91;"parameters"&#93;&#91;"tenant"&#93; == "demo"`; a false result fails this assertion. Within `test_scope_model_and_vector_guards`.

### Line 233

```text

```

Separate logical steps without changing execution.

### Line 234

```text

```

Separate logical steps without changing execution.

### Line 235

```text
def test_aware_timestamp_and_feature_scope(fake: FabricClient) -> None:
```

Define `test_aware_timestamp_and_feature_scope(fake: FabricClient)` with return type `None`.

### Line 236

```text
    with pytest.raises(ValidationError):
```

Enter resource context `pytest.raises(ValidationError)` and run its cleanup on exit. Within `test_aware_timestamp_and_feature_scope`.

### Line 237

```text
        document(ingested_at=datetime(2025, 1, 1))
```

Evaluate `document(ingested_at=datetime(2025, 1, 1))` for its documented operation or side effect. Within `test_aware_timestamp_and_feature_scope`.

### Line 238

```text
    now = datetime.now(UTC)
```

Set `now` from `datetime.now(UTC)`. Within `test_aware_timestamp_and_feature_scope`.

### Line 239

```text
    event = FeatureEvent(
```

Set `event` from `FeatureEvent(         tenant_id="other",         entity_id="e",         feature_name="x",         value=1,         event_time=now,         available_at=now,     )`. Within `test_aware_timestamp_and_feature_scope`.

### Line 240

```text
        tenant_id="other",
```

Set `event` from `FeatureEvent(         tenant_id="other",         entity_id="e",         feature_name="x",         value=1,         event_time=now,         available_at=now,     )`. Within `test_aware_timestamp_and_feature_scope`.

### Line 241

```text
        entity_id="e",
```

Set `event` from `FeatureEvent(         tenant_id="other",         entity_id="e",         feature_name="x",         value=1,         event_time=now,         available_at=now,     )`. Within `test_aware_timestamp_and_feature_scope`.

### Line 242

```text
        feature_name="x",
```

Set `event` from `FeatureEvent(         tenant_id="other",         entity_id="e",         feature_name="x",         value=1,         event_time=now,         available_at=now,     )`. Within `test_aware_timestamp_and_feature_scope`.

### Line 243

```text
        value=1,
```

Set `event` from `FeatureEvent(         tenant_id="other",         entity_id="e",         feature_name="x",         value=1,         event_time=now,         available_at=now,     )`. Within `test_aware_timestamp_and_feature_scope`.

### Line 244

```text
        event_time=now,
```

Set `event` from `FeatureEvent(         tenant_id="other",         entity_id="e",         feature_name="x",         value=1,         event_time=now,         available_at=now,     )`. Within `test_aware_timestamp_and_feature_scope`.

### Line 245

```text
        available_at=now,
```

Set `event` from `FeatureEvent(         tenant_id="other",         entity_id="e",         feature_name="x",         value=1,         event_time=now,         available_at=now,     )`. Within `test_aware_timestamp_and_feature_scope`.

### Line 246

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_aware_timestamp_and_feature_scope`.

### Line 247

```text
    with pytest.raises(TenantError):
```

Enter resource context `pytest.raises(TenantError)` and run its cleanup on exit. Within `test_aware_timestamp_and_feature_scope`.

### Line 248

```text
        fake.insert_features([event])
```

Evaluate `fake.insert_features(&#91;event&#93;)` for its documented operation or side effect. Within `test_aware_timestamp_and_feature_scope`.

### Line 249

```text
    with pytest.raises(ValidationError):
```

Enter resource context `pytest.raises(ValidationError)` and run its cleanup on exit. Within `test_aware_timestamp_and_feature_scope`.

### Line 250

```text
        FeatureEvent.model_validate(event.model_dump() | {"event_time": now.replace(tzinfo=None)})
```

Evaluate `FeatureEvent.model_validate(event.model_dump() | {"event_time": now.replace(tzinfo=None)})` for its documented operation or side effect. Within `test_aware_timestamp_and_feature_scope`.

### Line 251

```text
    assert document(ingested_at=now).ingested_at == now
```

Require `document(ingested_at=now).ingested_at == now`; a false result fails this assertion. Within `test_aware_timestamp_and_feature_scope`.

### Line 252

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_aware_timestamp_and_feature_scope`.

### Line 253

```text
        fake.get_features_as_of("e", ["x"], at=now.replace(tzinfo=None))
```

Evaluate `fake.get_features_as_of("e", &#91;"x"&#93;, at=now.replace(tzinfo=None))` for its documented operation or side effect. Within `test_aware_timestamp_and_feature_scope`.

### Line 254

```text
    with pytest.raises(ValueError):
```

Enter resource context `pytest.raises(ValueError)` and run its cleanup on exit. Within `test_aware_timestamp_and_feature_scope`.

### Line 255

```text
        fake.get_features_as_of("e", ["x"], at=now, max_age_seconds=-1)
```

Evaluate `fake.get_features_as_of("e", &#91;"x"&#93;, at=now, max_age_seconds=-1)` for its documented operation or side effect. Within `test_aware_timestamp_and_feature_scope`.

### Line 256

```text

```

Separate logical steps without changing execution.

### Line 257

```text

```

Separate logical steps without changing execution.

### Line 258

```text
def test_feature_missing_and_freshness(fake: FabricClient, transport: Mock) -> None:
```

Define `test_feature_missing_and_freshness(fake: FabricClient, transport: Mock)` with return type `None`.

### Line 259

```text
    now = datetime.now(UTC)
```

Set `now` from `datetime.now(UTC)`. Within `test_feature_missing_and_freshness`.

### Line 260

```text
    transport.query.return_value = SimpleNamespace(
```

Set `transport.query.return_value` from `SimpleNamespace(         column_names=&#91;"feature_name", "value", "event_time", "available_at"&#93;,         result_rows=&#91;&#91;"x", 3.0, now - timedelta(hours=2), now - timedelta(hours=1)&#93;&#93;,     )`. Within `test_feature_missing_and_freshness`.

### Line 261

```text
        column_names=["feature_name", "value", "event_time", "available_at"],
```

Set `transport.query.return_value` from `SimpleNamespace(         column_names=&#91;"feature_name", "value", "event_time", "available_at"&#93;,         result_rows=&#91;&#91;"x", 3.0, now - timedelta(hours=2), now - timedelta(hours=1)&#93;&#93;,     )`. Within `test_feature_missing_and_freshness`.

### Line 262

```text
        result_rows=[["x", 3.0, now - timedelta(hours=2), now - timedelta(hours=1)]],
```

Set `transport.query.return_value` from `SimpleNamespace(         column_names=&#91;"feature_name", "value", "event_time", "available_at"&#93;,         result_rows=&#91;&#91;"x", 3.0, now - timedelta(hours=2), now - timedelta(hours=1)&#93;&#93;,     )`. Within `test_feature_missing_and_freshness`.

### Line 263

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_feature_missing_and_freshness`.

### Line 264

```text
    rows = fake.get_features_as_of("e", ["x", "missing"], at=now, max_age_seconds=60)
```

Set `rows` from `fake.get_features_as_of("e", &#91;"x", "missing"&#93;, at=now, max_age_seconds=60)`. Within `test_feature_missing_and_freshness`.

### Line 265

```text
    assert rows[0].value == 3.0 and rows[0].stale
```

Require `rows&#91;0&#93;.value == 3.0 and rows&#91;0&#93;.stale`; a false result fails this assertion. Within `test_feature_missing_and_freshness`.

### Line 266

```text
    assert rows[1].value is None and not rows[1].stale
```

Require `rows&#91;1&#93;.value is None and not rows&#91;1&#93;.stale`; a false result fails this assertion. Within `test_feature_missing_and_freshness`.

### Line 267

```text
    assert transport.query.call_args.kwargs["parameters"]["available"] == now
```

Require `transport.query.call_args.kwargs&#91;"parameters"&#93;&#91;"available"&#93; == now`; a false result fails this assertion. Within `test_feature_missing_and_freshness`.

### Line 268

```text

```

Separate logical steps without changing execution.

### Line 269

```text

```

Separate logical steps without changing execution.

### Line 270

```text
async def test_async_queue_cancellation_retains_slot_and_drains() -> None:
```

Define asynchronous `test_async_queue_cancellation_retains_slot_and_drains()` with return type `None`.

### Line 271

```text
    started, release = threading.Event(), threading.Event()
```

Set `started, release` from `threading.Event(), threading.Event()`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 272

```text
    driver = Mock()
```

Set `driver` from `Mock()`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 273

```text
    active = 0
```

Set `active` from `0`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 274

```text
    peak = 0
```

Set `peak` from `0`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 275

```text
    lock = threading.Lock()
```

Set `lock` from `threading.Lock()`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 276

```text

```

Separate logical steps without changing execution.

### Line 277

```text
    def blocking(*args: object, **kwargs: object) -> QueryResult:
```

Define `blocking(*args: object, **kwargs: object)` with return type `QueryResult`.

### Line 278

```text
        nonlocal active, peak
```

Complete `Nonlocal` syntax in the surrounding operation. Within `blocking`.

### Line 279

```text
        with lock:
```

Enter resource context `lock` and run its cleanup on exit. Within `blocking`.

### Line 280

```text
            active += 1
```

Update `active` using `Add` and `1`. Within `blocking`.

### Line 281

```text
            peak = max(peak, active)
```

Set `peak` from `max(peak, active)`. Within `blocking`.

### Line 282

```text
        started.set()
```

Evaluate `started.set()` for its documented operation or side effect. Within `blocking`.

### Line 283

```text
        assert release.wait(5), "test release event timed out"
```

Require `release.wait(5)`; a false result fails this assertion. Within `blocking`.

### Line 284

```text
        with lock:
```

Enter resource context `lock` and run its cleanup on exit. Within `blocking`.

### Line 285

```text
            active -= 1
```

Update `active` using `Sub` and `1`. Within `blocking`.

### Line 286

```text
        return QueryResult(columns=("n",), rows=((1,),), query_id="synthetic")
```

Return `QueryResult(columns=("n",), rows=((1,),), query_id="synthetic")` to the caller. Within `blocking`.

### Line 287

```text

```

Separate logical steps without changing execution.

### Line 288

```text
    driver.query.side_effect = blocking
```

Set `driver.query.side_effect` from `blocking`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 289

```text
    config = FabricConfig(max_concurrency=1, queue_capacity=1)
```

Set `config` from `FabricConfig(max_concurrency=1, queue_capacity=1)`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 290

```text
    async with AsyncFabricClient(config, client=driver) as client:
```

Enter resource context `AsyncFabricClient(config, client=driver)` and run its cleanup on exit. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 291

```text
        first = asyncio.create_task(client.query("SELECT 1"))
```

Set `first` from `asyncio.create_task(client.query("SELECT 1"))`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 292

```text
        assert await asyncio.to_thread(started.wait, 3)
```

Require `await asyncio.to_thread(started.wait, 3)`; a false result fails this assertion. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 293

```text
        second = asyncio.create_task(client.query("SELECT 1"))
```

Set `second` from `asyncio.create_task(client.query("SELECT 1"))`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 294

```text
        await asyncio.sleep(0)
```

Evaluate `await asyncio.sleep(0)` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 295

```text
        with pytest.raises(QueueFullError):
```

Enter resource context `pytest.raises(QueueFullError)` and run its cleanup on exit. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 296

```text
            await client.query("SELECT 1")
```

Evaluate `await client.query("SELECT 1")` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 297

```text
        first.cancel()
```

Evaluate `first.cancel()` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 298

```text
        with pytest.raises(asyncio.CancelledError):
```

Enter resource context `pytest.raises(asyncio.CancelledError)` and run its cleanup on exit. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 299

```text
            await first
```

Evaluate `await first` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 300

```text
        with pytest.raises(QueueFullError):
```

Enter resource context `pytest.raises(QueueFullError)` and run its cleanup on exit. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 301

```text
            await client.query("SELECT 1")
```

Evaluate `await client.query("SELECT 1")` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 302

```text
        shutdown = asyncio.create_task(client.close())
```

Set `shutdown` from `asyncio.create_task(client.close())`. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 303

```text
        await asyncio.sleep(0)
```

Evaluate `await asyncio.sleep(0)` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 304

```text
        assert not shutdown.done()
```

Require `not shutdown.done()`; a false result fails this assertion. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 305

```text
        release.set()
```

Evaluate `release.set()` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 306

```text
        assert (await second).rows == ((1,),)
```

Require `(await second).rows == ((1,),)`; a false result fails this assertion. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 307

```text
        await shutdown
```

Evaluate `await shutdown` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 308

```text
        await client.close()
```

Evaluate `await client.close()` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 309

```text
    assert peak == 1
```

Require `peak == 1`; a false result fails this assertion. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 310

```text
    driver.close.assert_called_once()
```

Evaluate `driver.close.assert_called_once()` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 311

```text
    with pytest.raises(ClosedError):
```

Enter resource context `pytest.raises(ClosedError)` and run its cleanup on exit. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 312

```text
        await client.query("SELECT 1")
```

Evaluate `await client.query("SELECT 1")` for its documented operation or side effect. Within `test_async_queue_cancellation_retains_slot_and_drains`.

### Line 313

```text

```

Separate logical steps without changing execution.

### Line 314

```text

```

Separate logical steps without changing execution.

### Line 315

```text
async def test_async_unopened_and_failure_cleanup() -> None:
```

Define asynchronous `test_async_unopened_and_failure_cleanup()` with return type `None`.

### Line 316

```text
    client = AsyncFabricClient(FabricConfig())
```

Set `client` from `AsyncFabricClient(FabricConfig())`. Within `test_async_unopened_and_failure_cleanup`.

### Line 317

```text
    with pytest.raises(ClosedError):
```

Enter resource context `pytest.raises(ClosedError)` and run its cleanup on exit. Within `test_async_unopened_and_failure_cleanup`.

### Line 318

```text
        await client.query("SELECT 1")
```

Evaluate `await client.query("SELECT 1")` for its documented operation or side effect. Within `test_async_unopened_and_failure_cleanup`.

### Line 319

```text
    await client.close()
```

Evaluate `await client.close()` for its documented operation or side effect. Within `test_async_unopened_and_failure_cleanup`.

### Line 320

```text
    driver = Mock()
```

Set `driver` from `Mock()`. Within `test_async_unopened_and_failure_cleanup`.

### Line 321

```text
    driver.query.side_effect = QueryError("safe failure")
```

Set `driver.query.side_effect` from `QueryError("safe failure")`. Within `test_async_unopened_and_failure_cleanup`.

### Line 322

```text
    async with AsyncFabricClient(FabricConfig(), client=driver) as scoped:
```

Enter resource context `AsyncFabricClient(FabricConfig(), client=driver)` and run its cleanup on exit. Within `test_async_unopened_and_failure_cleanup`.

### Line 323

```text
        with pytest.raises(QueryError):
```

Enter resource context `pytest.raises(QueryError)` and run its cleanup on exit. Within `test_async_unopened_and_failure_cleanup`.

### Line 324

```text
            await scoped.query("SELECT 1")
```

Evaluate `await scoped.query("SELECT 1")` for its documented operation or side effect. Within `test_async_unopened_and_failure_cleanup`.

### Line 325

```text
        driver.insert_rows.return_value = "receipt"
```

Set `driver.insert_rows.return_value` from `"receipt"`. Within `test_async_unopened_and_failure_cleanup`.

### Line 326

```text
        assert await scoped.insert_rows("x", [[1]], column_names=["v"]) == "receipt"
```

Require `await scoped.insert_rows("x", &#91;&#91;1&#93;&#93;, column_names=&#91;"v"&#93;) == "receipt"`; a false result fails this assertion. Within `test_async_unopened_and_failure_cleanup`.

### Line 327

```text
        driver.insert_documents.return_value = "documents"
```

Set `driver.insert_documents.return_value` from `"documents"`. Within `test_async_unopened_and_failure_cleanup`.

### Line 328

```text
        assert await scoped.insert_documents([]) == "documents"
```

Require `await scoped.insert_documents(&#91;&#93;) == "documents"`; a false result fails this assertion. Within `test_async_unopened_and_failure_cleanup`.

### Line 329

```text
        driver.search_vectors.return_value = []
```

Set `driver.search_vectors.return_value` from `&#91;&#93;`. Within `test_async_unopened_and_failure_cleanup`.

### Line 330

```text
        assert await scoped.search_vectors([1]) == []
```

Require `await scoped.search_vectors(&#91;1&#93;) == &#91;&#93;`; a false result fails this assertion. Within `test_async_unopened_and_failure_cleanup`.

### Line 331

```text

```

Separate logical steps without changing execution.

### Line 332

```text

```

Separate logical steps without changing execution.

### Line 333

```text
async def test_async_constructor_failure_shuts_down_executor(
```

Define asynchronous `test_async_constructor_failure_shuts_down_executor(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 334

```text
    monkeypatch: pytest.MonkeyPatch,
```

Define asynchronous `test_async_constructor_failure_shuts_down_executor(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 335

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 336

```text
    monkeypatch.setattr(
```

Evaluate `monkeypatch.setattr(         "ai_fabric.concurrency.FabricClient",         Mock(side_effect=QueryError("safe connection failure")),     )` for its documented operation or side effect. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 337

```text
        "ai_fabric.concurrency.FabricClient",
```

Evaluate `monkeypatch.setattr(         "ai_fabric.concurrency.FabricClient",         Mock(side_effect=QueryError("safe connection failure")),     )` for its documented operation or side effect. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 338

```text
        Mock(side_effect=QueryError("safe connection failure")),
```

Evaluate `monkeypatch.setattr(         "ai_fabric.concurrency.FabricClient",         Mock(side_effect=QueryError("safe connection failure")),     )` for its documented operation or side effect. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 339

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 340

```text
    client = AsyncFabricClient(FabricConfig())
```

Set `client` from `AsyncFabricClient(FabricConfig())`. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 341

```text
    shutdown = Mock(wraps=client._executor.shutdown)
```

Set `shutdown` from `Mock(wraps=client._executor.shutdown)`. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 342

```text
    monkeypatch.setattr(client._executor, "shutdown", shutdown)
```

Evaluate `monkeypatch.setattr(client._executor, "shutdown", shutdown)` for its documented operation or side effect. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 343

```text
    try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 344

```text
        with pytest.raises(QueryError, match="safe connection failure"):
```

Enter resource context `pytest.raises(QueryError, match="safe connection failure")` and run its cleanup on exit. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 345

```text
            await client.__aenter__()
```

Evaluate `await client.__aenter__()` for its documented operation or side effect. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 346

```text
        shutdown.assert_called_once()
```

Evaluate `shutdown.assert_called_once()` for its documented operation or side effect. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 347

```text
    finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 348

```text
        if not shutdown.called:
```

Select the branch using `not shutdown.called`. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 349

```text
            await client.close()
```

Evaluate `await client.close()` for its documented operation or side effect. Within `test_async_constructor_failure_shuts_down_executor`.

### Line 350

```text

```

Separate logical steps without changing execution.

### Line 351

```text

```

Separate logical steps without changing execution.

### Line 352

```text
async def test_async_cancelled_startup_closes_late_connection(
```

Define asynchronous `test_async_cancelled_startup_closes_late_connection(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 353

```text
    monkeypatch: pytest.MonkeyPatch,
```

Define asynchronous `test_async_cancelled_startup_closes_late_connection(monkeypatch: pytest.MonkeyPatch)` with return type `None`.

### Line 354

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 355

```text
    started, release = threading.Event(), threading.Event()
```

Set `started, release` from `threading.Event(), threading.Event()`. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 356

```text
    initialized = Mock()
```

Set `initialized` from `Mock()`. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 357

```text

```

Separate logical steps without changing execution.

### Line 358

```text
    def connect(*args: object) -> Mock:
```

Define `connect(*args: object)` with return type `Mock`.

### Line 359

```text
        started.set()
```

Evaluate `started.set()` for its documented operation or side effect. Within `connect`.

### Line 360

```text
        assert release.wait(5), "startup test release event timed out"
```

Require `release.wait(5)`; a false result fails this assertion. Within `connect`.

### Line 361

```text
        return initialized
```

Return `initialized` to the caller. Within `connect`.

### Line 362

```text

```

Separate logical steps without changing execution.

### Line 363

```text
    monkeypatch.setattr("ai_fabric.concurrency.FabricClient", connect)
```

Evaluate `monkeypatch.setattr("ai_fabric.concurrency.FabricClient", connect)` for its documented operation or side effect. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 364

```text
    client = AsyncFabricClient(FabricConfig())
```

Set `client` from `AsyncFabricClient(FabricConfig())`. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 365

```text
    entering = asyncio.create_task(client.__aenter__())
```

Set `entering` from `asyncio.create_task(client.__aenter__())`. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 366

```text
    try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 367

```text
        assert await asyncio.to_thread(started.wait, 3)
```

Require `await asyncio.to_thread(started.wait, 3)`; a false result fails this assertion. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 368

```text
        entering.cancel()
```

Evaluate `entering.cancel()` for its documented operation or side effect. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 369

```text
        await asyncio.sleep(0)
```

Evaluate `await asyncio.sleep(0)` for its documented operation or side effect. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 370

```text
        assert not entering.done()
```

Require `not entering.done()`; a false result fails this assertion. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 371

```text
    finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 372

```text
        release.set()
```

Evaluate `release.set()` for its documented operation or side effect. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 373

```text
    with pytest.raises(asyncio.CancelledError):
```

Enter resource context `pytest.raises(asyncio.CancelledError)` and run its cleanup on exit. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 374

```text
        await entering
```

Evaluate `await entering` for its documented operation or side effect. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 375

```text
    initialized.close.assert_called_once()
```

Evaluate `initialized.close.assert_called_once()` for its documented operation or side effect. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 376

```text
    with pytest.raises(ClosedError):
```

Enter resource context `pytest.raises(ClosedError)` and run its cleanup on exit. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 377

```text
        await client.__aenter__()
```

Evaluate `await client.__aenter__()` for its documented operation or side effect. Within `test_async_cancelled_startup_closes_late_connection`.

### Line 378

```text
    await client.close()
```

Evaluate `await client.close()` for its documented operation or side effect. Within `test_async_cancelled_startup_closes_late_connection`.
