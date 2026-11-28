# `tests/integration/test_core.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `6470e3417121c0683ee39129a6c2ff5ba089dcb981212648793d7396d002244b` · 244 source lines.

[Source](../../../../tests/integration/test_core.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Real service acceptance tests; never infer database behavior from test doubles."""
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
import socket
```

Load dependencies: `socket`. At module initialization.

### Line 5

```text
import time
```

Load dependencies: `time`. At module initialization.

### Line 6

```text
from datetime import UTC, datetime, timedelta
```

Import `UTC, datetime, timedelta` from `datetime`. At module initialization.

### Line 7

```text
from uuid import uuid4
```

Import `uuid4` from `uuid`. At module initialization.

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

```

Separate logical steps without changing execution.

### Line 14

```text
from ai_fabric import (
```

Import `AsyncFabricClient, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, TenantError` from `ai_fabric`. At module initialization.

### Line 15

```text
    AsyncFabricClient,
```

Import `AsyncFabricClient, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, TenantError` from `ai_fabric`. At module initialization.

### Line 16

```text
    Document,
```

Import `AsyncFabricClient, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, TenantError` from `ai_fabric`. At module initialization.

### Line 17

```text
    FabricClient,
```

Import `AsyncFabricClient, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, TenantError` from `ai_fabric`. At module initialization.

### Line 18

```text
    FabricConfig,
```

Import `AsyncFabricClient, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, TenantError` from `ai_fabric`. At module initialization.

### Line 19

```text
    FeatureEvent,
```

Import `AsyncFabricClient, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, TenantError` from `ai_fabric`. At module initialization.

### Line 20

```text
    QueryError,
```

Import `AsyncFabricClient, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, TenantError` from `ai_fabric`. At module initialization.

### Line 21

```text
    TenantError,
```

Import `AsyncFabricClient, Document, FabricClient, FabricConfig, FeatureEvent, QueryError, TenantError` from `ai_fabric`. At module initialization.

### Line 22

```text
)
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 23

```text

```

Separate logical steps without changing execution.

### Line 24

```text
pytestmark = pytest.mark.integration
```

Set `pytestmark` from `pytest.mark.integration`. At module initialization.

### Line 25

```text

```

Separate logical steps without changing execution.

### Line 26

```text

```

Separate logical steps without changing execution.

### Line 27

```text
def make_document(tenant: str, document_id: str, vector: list[float], **values: object) -> Document:
```

Define `make_document(tenant: str, document_id: str, vector: list&#91;float&#93;, **values: object)` with return type `Document`.

### Line 28

```text
    return Document.model_validate(
```

Return `Document.model_validate(         {             "tenant_id": tenant,             "document_id": document_id,             "text": "Source " + document_id,             "embedding": vector,             "model_version": "test",         }         | values     )` to the caller. Within `make_document`.

### Line 29

```text
        {
```

Return `Document.model_validate(         {             "tenant_id": tenant,             "document_id": document_id,             "text": "Source " + document_id,             "embedding": vector,             "model_version": "test",         }         | values     )` to the caller. Within `make_document`.

### Line 30

```text
            "tenant_id": tenant,
```

Return `Document.model_validate(         {             "tenant_id": tenant,             "document_id": document_id,             "text": "Source " + document_id,             "embedding": vector,             "model_version": "test",         }         | values     )` to the caller. Within `make_document`.

### Line 31

```text
            "document_id": document_id,
```

Return `Document.model_validate(         {             "tenant_id": tenant,             "document_id": document_id,             "text": "Source " + document_id,             "embedding": vector,             "model_version": "test",         }         | values     )` to the caller. Within `make_document`.

### Line 32

```text
            "text": "Source " + document_id,
```

Return `Document.model_validate(         {             "tenant_id": tenant,             "document_id": document_id,             "text": "Source " + document_id,             "embedding": vector,             "model_version": "test",         }         | values     )` to the caller. Within `make_document`.

### Line 33

```text
            "embedding": vector,
```

Return `Document.model_validate(         {             "tenant_id": tenant,             "document_id": document_id,             "text": "Source " + document_id,             "embedding": vector,             "model_version": "test",         }         | values     )` to the caller. Within `make_document`.

### Line 34

```text
            "model_version": "test",
```

Return `Document.model_validate(         {             "tenant_id": tenant,             "document_id": document_id,             "text": "Source " + document_id,             "embedding": vector,             "model_version": "test",         }         | values     )` to the caller. Within `make_document`.

### Line 35

```text
        }
```

Close the multi-line expression for the surrounding statement. Within `make_document`.

### Line 36

```text
        | values
```

Return `Document.model_validate(         {             "tenant_id": tenant,             "document_id": document_id,             "text": "Source " + document_id,             "embedding": vector,             "model_version": "test",         }         | values     )` to the caller. Within `make_document`.

### Line 37

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `make_document`.

### Line 38

```text

```

Separate logical steps without changing execution.

### Line 39

```text

```

Separate logical steps without changing execution.

### Line 40

```text
def test_typed_parameters_conversion_and_null_round_trip(client: FabricClient) -> None:
```

Define `test_typed_parameters_conversion_and_null_round_trip(client: FabricClient)` with return type `None`.

### Line 41

```text
    client.command("""CREATE TABLE conversion (
```

Evaluate `client.command("""CREATE TABLE conversion (         id UInt64, amount Nullable(Float64), timestamp Nullable(DateTime64(6, 'UTC')),         values Array(Int64)) ENGINE=MergeTree ORDER BY id""")` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 42

```text
        id UInt64, amount Nullable(Float64), timestamp Nullable(DateTime64(6, 'UTC')),
```

Evaluate `client.command("""CREATE TABLE conversion (         id UInt64, amount Nullable(Float64), timestamp Nullable(DateTime64(6, 'UTC')),         values Array(Int64)) ENGINE=MergeTree ORDER BY id""")` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 43

```text
        values Array(Int64)) ENGINE=MergeTree ORDER BY id""")
```

Evaluate `client.command("""CREATE TABLE conversion (         id UInt64, amount Nullable(Float64), timestamp Nullable(DateTime64(6, 'UTC')),         values Array(Int64)) ENGINE=MergeTree ORDER BY id""")` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 44

```text
    instant = datetime(2025, 2, 3, 4, 5, 6, 123456, tzinfo=UTC)
```

Set `instant` from `datetime(2025, 2, 3, 4, 5, 6, 123456, tzinfo=UTC)`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 45

```text
    receipt = client.insert_dataframe(
```

Set `receipt` from `client.insert_dataframe(         "conversion",         pd.DataFrame(             {                 "id": &#91;1, 2&#93;,                 "amount": &#91;1.25, None&#93;,                 "timestamp": &#91;instant, pd.NaT&#93;,                 "values": &#91;&#91;1, 2&#93;, &#91;&#93;&#93;,             }         ),     )`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 46

```text
        "conversion",
```

Set `receipt` from `client.insert_dataframe(         "conversion",         pd.DataFrame(             {                 "id": &#91;1, 2&#93;,                 "amount": &#91;1.25, None&#93;,                 "timestamp": &#91;instant, pd.NaT&#93;,                 "values": &#91;&#91;1, 2&#93;, &#91;&#93;&#93;,             }         ),     )`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 47

```text
        pd.DataFrame(
```

Set `receipt` from `client.insert_dataframe(         "conversion",         pd.DataFrame(             {                 "id": &#91;1, 2&#93;,                 "amount": &#91;1.25, None&#93;,                 "timestamp": &#91;instant, pd.NaT&#93;,                 "values": &#91;&#91;1, 2&#93;, &#91;&#93;&#93;,             }         ),     )`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 48

```text
            {
```

Set `receipt` from `client.insert_dataframe(         "conversion",         pd.DataFrame(             {                 "id": &#91;1, 2&#93;,                 "amount": &#91;1.25, None&#93;,                 "timestamp": &#91;instant, pd.NaT&#93;,                 "values": &#91;&#91;1, 2&#93;, &#91;&#93;&#93;,             }         ),     )`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 49

```text
                "id": [1, 2],
```

Set `receipt` from `client.insert_dataframe(         "conversion",         pd.DataFrame(             {                 "id": &#91;1, 2&#93;,                 "amount": &#91;1.25, None&#93;,                 "timestamp": &#91;instant, pd.NaT&#93;,                 "values": &#91;&#91;1, 2&#93;, &#91;&#93;&#93;,             }         ),     )`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 50

```text
                "amount": [1.25, None],
```

Set `receipt` from `client.insert_dataframe(         "conversion",         pd.DataFrame(             {                 "id": &#91;1, 2&#93;,                 "amount": &#91;1.25, None&#93;,                 "timestamp": &#91;instant, pd.NaT&#93;,                 "values": &#91;&#91;1, 2&#93;, &#91;&#93;&#93;,             }         ),     )`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 51

```text
                "timestamp": [instant, pd.NaT],
```

Set `receipt` from `client.insert_dataframe(         "conversion",         pd.DataFrame(             {                 "id": &#91;1, 2&#93;,                 "amount": &#91;1.25, None&#93;,                 "timestamp": &#91;instant, pd.NaT&#93;,                 "values": &#91;&#91;1, 2&#93;, &#91;&#93;&#93;,             }         ),     )`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 52

```text
                "values": [[1, 2], []],
```

Set `receipt` from `client.insert_dataframe(         "conversion",         pd.DataFrame(             {                 "id": &#91;1, 2&#93;,                 "amount": &#91;1.25, None&#93;,                 "timestamp": &#91;instant, pd.NaT&#93;,                 "values": &#91;&#91;1, 2&#93;, &#91;&#93;&#93;,             }         ),     )`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 53

```text
            }
```

Close the multi-line expression for the surrounding statement. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 54

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 55

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 56

```text
    assert receipt.rows == 2 and receipt.batches == 1
```

Require `receipt.rows == 2 and receipt.batches == 1`; a false result fails this assertion. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 57

```text
    client.insert_arrow(
```

Evaluate `client.insert_arrow(         "conversion",         pa.table(             {                 "id": pa.array(&#91;3&#93;, type=pa.uint64()),                 "amount": &#91;None&#93;,                 "timestamp": pa.array(&#91;instant&#93;, type=pa.timestamp("us", tz="UTC")),                 "values": &#91;&#91;3&#93;&#93;,             }         ),     )` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 58

```text
        "conversion",
```

Evaluate `client.insert_arrow(         "conversion",         pa.table(             {                 "id": pa.array(&#91;3&#93;, type=pa.uint64()),                 "amount": &#91;None&#93;,                 "timestamp": pa.array(&#91;instant&#93;, type=pa.timestamp("us", tz="UTC")),                 "values": &#91;&#91;3&#93;&#93;,             }         ),     )` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 59

```text
        pa.table(
```

Evaluate `client.insert_arrow(         "conversion",         pa.table(             {                 "id": pa.array(&#91;3&#93;, type=pa.uint64()),                 "amount": &#91;None&#93;,                 "timestamp": pa.array(&#91;instant&#93;, type=pa.timestamp("us", tz="UTC")),                 "values": &#91;&#91;3&#93;&#93;,             }         ),     )` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 60

```text
            {
```

Evaluate `client.insert_arrow(         "conversion",         pa.table(             {                 "id": pa.array(&#91;3&#93;, type=pa.uint64()),                 "amount": &#91;None&#93;,                 "timestamp": pa.array(&#91;instant&#93;, type=pa.timestamp("us", tz="UTC")),                 "values": &#91;&#91;3&#93;&#93;,             }         ),     )` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 61

```text
                "id": pa.array([3], type=pa.uint64()),
```

Evaluate `client.insert_arrow(         "conversion",         pa.table(             {                 "id": pa.array(&#91;3&#93;, type=pa.uint64()),                 "amount": &#91;None&#93;,                 "timestamp": pa.array(&#91;instant&#93;, type=pa.timestamp("us", tz="UTC")),                 "values": &#91;&#91;3&#93;&#93;,             }         ),     )` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 62

```text
                "amount": [None],
```

Evaluate `client.insert_arrow(         "conversion",         pa.table(             {                 "id": pa.array(&#91;3&#93;, type=pa.uint64()),                 "amount": &#91;None&#93;,                 "timestamp": pa.array(&#91;instant&#93;, type=pa.timestamp("us", tz="UTC")),                 "values": &#91;&#91;3&#93;&#93;,             }         ),     )` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 63

```text
                "timestamp": pa.array([instant], type=pa.timestamp("us", tz="UTC")),
```

Evaluate `client.insert_arrow(         "conversion",         pa.table(             {                 "id": pa.array(&#91;3&#93;, type=pa.uint64()),                 "amount": &#91;None&#93;,                 "timestamp": pa.array(&#91;instant&#93;, type=pa.timestamp("us", tz="UTC")),                 "values": &#91;&#91;3&#93;&#93;,             }         ),     )` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 64

```text
                "values": [[3]],
```

Evaluate `client.insert_arrow(         "conversion",         pa.table(             {                 "id": pa.array(&#91;3&#93;, type=pa.uint64()),                 "amount": &#91;None&#93;,                 "timestamp": pa.array(&#91;instant&#93;, type=pa.timestamp("us", tz="UTC")),                 "values": &#91;&#91;3&#93;&#93;,             }         ),     )` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 65

```text
            }
```

Close the multi-line expression for the surrounding statement. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 66

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 67

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 68

```text
    rows = client.query(
```

Set `rows` from `client.query(         "SELECT * FROM conversion WHERE id >= {minimum:UInt64} ORDER BY id", {"minimum": 1}     ).dictionaries()`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 69

```text
        "SELECT * FROM conversion WHERE id >= {minimum:UInt64} ORDER BY id", {"minimum": 1}
```

Set `rows` from `client.query(         "SELECT * FROM conversion WHERE id >= {minimum:UInt64} ORDER BY id", {"minimum": 1}     ).dictionaries()`. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 70

```text
    ).dictionaries()
```

Close the multi-line expression for the surrounding statement. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 71

```text
    assert rows[0] == {"id": 1, "amount": 1.25, "timestamp": instant, "values": [1, 2]}
```

Require `rows&#91;0&#93; == {"id": 1, "amount": 1.25, "timestamp": instant, "values": &#91;1, 2&#93;}`; a false result fails this assertion. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 72

```text
    assert rows[1] == {"id": 2, "amount": None, "timestamp": None, "values": []}
```

Require `rows&#91;1&#93; == {"id": 2, "amount": None, "timestamp": None, "values": &#91;&#93;}`; a false result fails this assertion. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 73

```text
    assert rows[2]["amount"] is None and rows[2]["timestamp"] == instant
```

Require `rows&#91;2&#93;&#91;"amount"&#93; is None and rows&#91;2&#93;&#91;"timestamp"&#93; == instant`; a false result fails this assertion. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 74

```text
    client.command("CREATE TABLE numeric (a Int64,b Int64) ENGINE=MergeTree ORDER BY a")
```

Evaluate `client.command("CREATE TABLE numeric (a Int64,b Int64) ENGINE=MergeTree ORDER BY a")` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 75

```text
    client.insert_numpy("numeric", np.array([[1, 2], [3, 4]]), column_names=["a", "b"])
```

Evaluate `client.insert_numpy("numeric", np.array(&#91;&#91;1, 2&#93;, &#91;3, 4&#93;&#93;), column_names=&#91;"a", "b"&#93;)` for its documented operation or side effect. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 76

```text
    assert client.query("SELECT * FROM numeric ORDER BY a").rows == ((1, 2), (3, 4))
```

Require `client.query("SELECT * FROM numeric ORDER BY a").rows == ((1, 2), (3, 4))`; a false result fails this assertion. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 77

```text
    assert (
```

Require `client.query("SELECT {payload:String}", {"payload": "'; DROP TABLE numeric; --"}).rows&#91;0&#93;&#91;0&#93;         == "'; DROP TABLE numeric; --"`; a false result fails this assertion. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 78

```text
        client.query("SELECT {payload:String}", {"payload": "'; DROP TABLE numeric; --"}).rows[0][0]
```

Require `client.query("SELECT {payload:String}", {"payload": "'; DROP TABLE numeric; --"}).rows&#91;0&#93;&#91;0&#93;         == "'; DROP TABLE numeric; --"`; a false result fails this assertion. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 79

```text
        == "'; DROP TABLE numeric; --"
```

Require `client.query("SELECT {payload:String}", {"payload": "'; DROP TABLE numeric; --"}).rows&#91;0&#93;&#91;0&#93;         == "'; DROP TABLE numeric; --"`; a false result fails this assertion. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 80

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_typed_parameters_conversion_and_null_round_trip`.

### Line 81

```text

```

Separate logical steps without changing execution.

### Line 82

```text

```

Separate logical steps without changing execution.

### Line 83

```text
def test_exact_retrieval_filter_scope_version_and_delete(client: FabricClient) -> None:
```

Define `test_exact_retrieval_filter_scope_version_and_delete(client: FabricClient)` with return type `None`.

### Line 84

```text
    tenant = client.config.tenant_id
```

Set `tenant` from `client.config.tenant_id`. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 85

```text
    client.insert_documents(
```

Evaluate `client.insert_documents(         &#91;             make_document(tenant, "a", &#91;1, 0, 0&#93;, metadata={"category": "sdk"}),             make_document(tenant, "b", &#91;0, 1, 0&#93;, metadata={"category": "stream"}),         &#93;     )` for its documented operation or side effect. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 86

```text
        [
```

Evaluate `client.insert_documents(         &#91;             make_document(tenant, "a", &#91;1, 0, 0&#93;, metadata={"category": "sdk"}),             make_document(tenant, "b", &#91;0, 1, 0&#93;, metadata={"category": "stream"}),         &#93;     )` for its documented operation or side effect. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 87

```text
            make_document(tenant, "a", [1, 0, 0], metadata={"category": "sdk"}),
```

Evaluate `client.insert_documents(         &#91;             make_document(tenant, "a", &#91;1, 0, 0&#93;, metadata={"category": "sdk"}),             make_document(tenant, "b", &#91;0, 1, 0&#93;, metadata={"category": "stream"}),         &#93;     )` for its documented operation or side effect. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 88

```text
            make_document(tenant, "b", [0, 1, 0], metadata={"category": "stream"}),
```

Evaluate `client.insert_documents(         &#91;             make_document(tenant, "a", &#91;1, 0, 0&#93;, metadata={"category": "sdk"}),             make_document(tenant, "b", &#91;0, 1, 0&#93;, metadata={"category": "stream"}),         &#93;     )` for its documented operation or side effect. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 89

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 90

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 91

```text
    with FabricClient(client.config.model_copy(update={"tenant_id": "other"})) as other:
```

Enter resource context `FabricClient(client.config.model_copy(update={"tenant_id": "other"}))` and run its cleanup on exit. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 92

```text
        other.insert_documents([make_document("other", "private", [1, 0, 0])])
```

Evaluate `other.insert_documents(&#91;make_document("other", "private", &#91;1, 0, 0&#93;)&#93;)` for its documented operation or side effect. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 93

```text
    hits = client.search_vectors([1, 0, 0], k=2)
```

Set `hits` from `client.search_vectors(&#91;1, 0, 0&#93;, k=2)`. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 94

```text
    assert [hit.document.document_id for hit in hits] == ["a", "b"]
```

Require `&#91;hit.document.document_id for hit in hits&#93; == &#91;"a", "b"&#93;`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 95

```text
    assert hits[0].score == pytest.approx(1)
```

Require `hits&#91;0&#93;.score == pytest.approx(1)`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 96

```text
    assert hits[1].score == pytest.approx(0)
```

Require `hits&#91;1&#93;.score == pytest.approx(0)`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 97

```text
    assert [
```

Require `&#91;         h.document.document_id         for h in client.search_vectors(&#91;1, 0, 0&#93;, metadata={"category": "stream"})     &#93; == &#91;"b"&#93;`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 98

```text
        h.document.document_id
```

Require `&#91;         h.document.document_id         for h in client.search_vectors(&#91;1, 0, 0&#93;, metadata={"category": "stream"})     &#93; == &#91;"b"&#93;`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 99

```text
        for h in client.search_vectors([1, 0, 0], metadata={"category": "stream"})
```

Require `&#91;         h.document.document_id         for h in client.search_vectors(&#91;1, 0, 0&#93;, metadata={"category": "stream"})     &#93; == &#91;"b"&#93;`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 100

```text
    ] == ["b"]
```

Close the multi-line expression for the surrounding statement. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 101

```text
    assert client.search_vectors([1, 0, 0], metadata={"category": "' OR 1=1 --"}) == []
```

Require `client.search_vectors(&#91;1, 0, 0&#93;, metadata={"category": "' OR 1=1 --"}) == &#91;&#93;`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 102

```text
    client.insert_documents([make_document(tenant, "a", [0, 0, 1], version=2, text="updated")])
```

Evaluate `client.insert_documents(&#91;make_document(tenant, "a", &#91;0, 0, 1&#93;, version=2, text="updated")&#93;)` for its documented operation or side effect. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 103

```text
    assert sum(h.document.document_id == "a" for h in client.search_vectors([0, 0, 1])) == 1
```

Require `sum(h.document.document_id == "a" for h in client.search_vectors(&#91;0, 0, 1&#93;)) == 1`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 104

```text
    assert client.search_vectors([0, 0, 1])[0].document.text == "updated"
```

Require `client.search_vectors(&#91;0, 0, 1&#93;)&#91;0&#93;.document.text == "updated"`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 105

```text
    with pytest.raises(TenantError):
```

Enter resource context `pytest.raises(TenantError)` and run its cleanup on exit. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 106

```text
        client.insert_documents([make_document("other", "cross-tenant", [1, 0, 0])])
```

Evaluate `client.insert_documents(&#91;make_document("other", "cross-tenant", &#91;1, 0, 0&#93;)&#93;)` for its documented operation or side effect. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 107

```text
    client.delete_documents(["a"])
```

Evaluate `client.delete_documents(&#91;"a"&#93;)` for its documented operation or side effect. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 108

```text
    assert [h.document.document_id for h in client.search_vectors([1, 0, 0])] == ["b"]
```

Require `&#91;h.document.document_id for h in client.search_vectors(&#91;1, 0, 0&#93;)&#93; == &#91;"b"&#93;`; a false result fails this assertion. Within `test_exact_retrieval_filter_scope_version_and_delete`.

### Line 109

```text

```

Separate logical steps without changing execution.

### Line 110

```text

```

Separate logical steps without changing execution.

### Line 111

```text
def test_point_in_time_features_do_not_leak_future_availability(client: FabricClient) -> None:
```

Define `test_point_in_time_features_do_not_leak_future_availability(client: FabricClient)` with return type `None`.

### Line 112

```text
    tenant = client.config.tenant_id
```

Set `tenant` from `client.config.tenant_id`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 113

```text
    at = datetime(2025, 1, 10, tzinfo=UTC)
```

Set `at` from `datetime(2025, 1, 10, tzinfo=UTC)`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 114

```text
    common = {"tenant_id": tenant, "entity_id": "e", "feature_name": "count"}
```

Set `common` from `{"tenant_id": tenant, "entity_id": "e", "feature_name": "count"}`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 115

```text
    events = [
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 116

```text
        FeatureEvent(
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 117

```text
            **common,
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 118

```text
            value=1,
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 119

```text
            event_time=at - timedelta(days=2),
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 120

```text
            available_at=at - timedelta(days=1),
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 121

```text
            event_id="stable-1",
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 122

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 123

```text
        FeatureEvent(
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 124

```text
            **common,
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 125

```text
            value=999,
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 126

```text
            event_time=at - timedelta(hours=1),
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 127

```text
            available_at=at + timedelta(days=1),
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 128

```text
            event_id="late",
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 129

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 130

```text
        FeatureEvent(
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 131

```text
            **common,
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 132

```text
            value=888,
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 133

```text
            event_time=at + timedelta(hours=1),
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 134

```text
            available_at=at - timedelta(hours=1),
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 135

```text
            event_id="future-event",
```

Set `events` from `&#91;         FeatureEvent(             **common,             value=1,             event_time=at - timedelta(days=2),             available_at=at - timedelta(days=1),             event_id="stable-1",         ),         FeatureEvent(             **common,             value=999,             event_time=at - timedelta(hours=1),             available_at=at + timedelta(days=1),             event_id="late",         ),         FeatureEvent(             **common,             value=888,             event_time=at + timedelta(hours=1),             available_at=at - timedelta(hours=1),             event_id="future-event",         ),     &#93;`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 136

```text
        ),
```

Close the multi-line expression for the surrounding statement. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 137

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 138

```text
    client.insert_features(events)
```

Evaluate `client.insert_features(events)` for its documented operation or side effect. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 139

```text
    client.insert_features([events[0]])
```

Evaluate `client.insert_features(&#91;events&#91;0&#93;&#93;)` for its documented operation or side effect. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 140

```text
    values = client.get_features_as_of("e", ["count", "absent"], at=at, max_age_seconds=3600)
```

Set `values` from `client.get_features_as_of("e", &#91;"count", "absent"&#93;, at=at, max_age_seconds=3600)`. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 141

```text
    assert values[0].value == 1 and values[0].stale
```

Require `values&#91;0&#93;.value == 1 and values&#91;0&#93;.stale`; a false result fails this assertion. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 142

```text
    assert values[1].value is None and values[1].event_time is None
```

Require `values&#91;1&#93;.value is None and values&#91;1&#93;.event_time is None`; a false result fails this assertion. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 143

```text
    assert (
```

Require `client.get_features_as_of("e", &#91;"count"&#93;, at=at, available_at=at + timedelta(days=2))&#91;             0         &#93;.value         == 999`; a false result fails this assertion. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 144

```text
        client.get_features_as_of("e", ["count"], at=at, available_at=at + timedelta(days=2))[
```

Require `client.get_features_as_of("e", &#91;"count"&#93;, at=at, available_at=at + timedelta(days=2))&#91;             0         &#93;.value         == 999`; a false result fails this assertion. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 145

```text
            0
```

Require `client.get_features_as_of("e", &#91;"count"&#93;, at=at, available_at=at + timedelta(days=2))&#91;             0         &#93;.value         == 999`; a false result fails this assertion. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 146

```text
        ].value
```

Close the multi-line expression for the surrounding statement. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 147

```text
        == 999
```

Require `client.get_features_as_of("e", &#91;"count"&#93;, at=at, available_at=at + timedelta(days=2))&#91;             0         &#93;.value         == 999`; a false result fails this assertion. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 148

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 149

```text
    with FabricClient(client.config.model_copy(update={"tenant_id": "other"})) as other:
```

Enter resource context `FabricClient(client.config.model_copy(update={"tenant_id": "other"}))` and run its cleanup on exit. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 150

```text
        assert other.get_features_as_of("e", ["count"], at=at)[0].value is None
```

Require `other.get_features_as_of("e", &#91;"count"&#93;, at=at)&#91;0&#93;.value is None`; a false result fails this assertion. Within `test_point_in_time_features_do_not_leak_future_availability`.

### Line 151

```text

```

Separate logical steps without changing execution.

### Line 152

```text

```

Separate logical steps without changing execution.

### Line 153

```text
async def test_async_real_round_trip_and_concurrent_reads(client: FabricClient) -> None:
```

Define asynchronous `test_async_real_round_trip_and_concurrent_reads(client: FabricClient)` with return type `None`.

### Line 154

```text
    async with AsyncFabricClient(client.config) as asynchronous:
```

Enter resource context `AsyncFabricClient(client.config)` and run its cleanup on exit. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 155

```text
        values = await asyncio.gather(
```

Set `values` from `await asyncio.gather(             *(asynchronous.query("SELECT {n:UInt64}", {"n": i}) for i in range(8))         )`. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 156

```text
            *(asynchronous.query("SELECT {n:UInt64}", {"n": i}) for i in range(8))
```

Set `values` from `await asyncio.gather(             *(asynchronous.query("SELECT {n:UInt64}", {"n": i}) for i in range(8))         )`. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 157

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 158

```text
        assert [row.rows[0][0] for row in values] == list(range(8))
```

Require `&#91;row.rows&#91;0&#93;&#91;0&#93; for row in values&#93; == list(range(8))`; a false result fails this assertion. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 159

```text
        receipt = await asynchronous.insert_documents(
```

Set `receipt` from `await asynchronous.insert_documents(             &#91;make_document(client.config.tenant_id, "async", &#91;1, 0, 0&#93;)&#93;         )`. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 160

```text
            [make_document(client.config.tenant_id, "async", [1, 0, 0])]
```

Set `receipt` from `await asynchronous.insert_documents(             &#91;make_document(client.config.tenant_id, "async", &#91;1, 0, 0&#93;)&#93;         )`. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 161

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 162

```text
        assert receipt.rows == 1
```

Require `receipt.rows == 1`; a false result fails this assertion. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 163

```text
        assert (await asynchronous.search_vectors([1, 0, 0]))[0].document.document_id == "async"
```

Require `(await asynchronous.search_vectors(&#91;1, 0, 0&#93;))&#91;0&#93;.document.document_id == "async"`; a false result fails this assertion. Within `test_async_real_round_trip_and_concurrent_reads`.

### Line 164

```text

```

Separate logical steps without changing execution.

### Line 165

```text

```

Separate logical steps without changing execution.

### Line 166

```text
def test_database_denies_unprivileged_write_and_cross_tenant_reads(client: FabricClient) -> None:
```

Define `test_database_denies_unprivileged_write_and_cross_tenant_reads(client: FabricClient)` with return type `None`.

### Line 167

```text
    """Database row policies enforce isolation even when a caller bypasses SDK filters."""
```

Document the purpose and behavior of `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 168

```text
    tenant = "policy_demo"
```

Set `tenant` from `"policy_demo"`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 169

```text
    with FabricClient(client.config.model_copy(update={"tenant_id": tenant})) as allowed:
```

Enter resource context `FabricClient(client.config.model_copy(update={"tenant_id": tenant}))` and run its cleanup on exit. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 170

```text
        allowed.insert_documents([make_document(tenant, "allowed", [1, 0, 0])])
```

Evaluate `allowed.insert_documents(&#91;make_document(tenant, "allowed", &#91;1, 0, 0&#93;)&#93;)` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 171

```text
    with FabricClient(client.config.model_copy(update={"tenant_id": "other"})) as other:
```

Enter resource context `FabricClient(client.config.model_copy(update={"tenant_id": "other"}))` and run its cleanup on exit. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 172

```text
        other.insert_documents([make_document("other", "denied", [1, 0, 0])])
```

Evaluate `other.insert_documents(&#91;make_document("other", "denied", &#91;1, 0, 0&#93;)&#93;)` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 173

```text
    username = "test_reader_" + uuid4().hex
```

Set `username` from `"test_reader_" + uuid4().hex`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 174

```text
    policy = "tenant_policy_" + uuid4().hex
```

Set `policy` from `"tenant_policy_" + uuid4().hex`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 175

```text
    database = client.config.database
```

Set `database` from `client.config.database`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 176

```text
    client.command(f"CREATE USER {username} IDENTIFIED WITH no_password")
```

Evaluate `client.command(f"CREATE USER {username} IDENTIFIED WITH no_password")` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 177

```text
    try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 178

```text
        client.command(f"GRANT SELECT ON {database}.documents TO {username}")
```

Evaluate `client.command(f"GRANT SELECT ON {database}.documents TO {username}")` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 179

```text
        # Policy DDL persists its expression: a bound query parameter would remain in the AST.
```

Record the implementation rationale or boundary: Policy DDL persists its expression: a bound query parameter would remain in the AST.

### Line 180

```text
        client.command(
```

Evaluate `client.command(             f"CREATE ROW POLICY {policy} ON {database}.documents "             "USING tenant_id = 'policy_demo' TO " + username,         )` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 181

```text
            f"CREATE ROW POLICY {policy} ON {database}.documents "
```

Evaluate `client.command(             f"CREATE ROW POLICY {policy} ON {database}.documents "             "USING tenant_id = 'policy_demo' TO " + username,         )` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 182

```text
            "USING tenant_id = 'policy_demo' TO " + username,
```

Evaluate `client.command(             f"CREATE ROW POLICY {policy} ON {database}.documents "             "USING tenant_id = 'policy_demo' TO " + username,         )` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 183

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 184

```text
        with FabricClient(client.config.model_copy(update={"username": username})) as reader:
```

Enter resource context `FabricClient(client.config.model_copy(update={"username": username}))` and run its cleanup on exit. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 185

```text
            assert reader.query("SELECT document_id FROM documents").rows == (("allowed",),)
```

Require `reader.query("SELECT document_id FROM documents").rows == (("allowed",),)`; a false result fails this assertion. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 186

```text
            with pytest.raises(QueryError):
```

Enter resource context `pytest.raises(QueryError)` and run its cleanup on exit. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 187

```text
                reader.query("SELECT * FROM feature_events")
```

Evaluate `reader.query("SELECT * FROM feature_events")` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 188

```text
        # No grant for INSERT is present; use driver for an explicit permission rejection.
```

Record the implementation rationale or boundary: No grant for INSERT is present; use driver for an explicit permission rejection.

### Line 189

```text
        import clickhouse_connect
```

Load dependencies: `clickhouse_connect`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 190

```text
        from clickhouse_connect.driver.exceptions import DatabaseError
```

Import `DatabaseError` from `clickhouse_connect.driver.exceptions`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 191

```text

```

Separate logical steps without changing execution.

### Line 192

```text
        raw = clickhouse_connect.get_client(
```

Set `raw` from `clickhouse_connect.get_client(             host=client.config.host,             port=client.config.port,             username=username,             password="",             database=database,         )`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 193

```text
            host=client.config.host,
```

Set `raw` from `clickhouse_connect.get_client(             host=client.config.host,             port=client.config.port,             username=username,             password="",             database=database,         )`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 194

```text
            port=client.config.port,
```

Set `raw` from `clickhouse_connect.get_client(             host=client.config.host,             port=client.config.port,             username=username,             password="",             database=database,         )`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 195

```text
            username=username,
```

Set `raw` from `clickhouse_connect.get_client(             host=client.config.host,             port=client.config.port,             username=username,             password="",             database=database,         )`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 196

```text
            password="",
```

Set `raw` from `clickhouse_connect.get_client(             host=client.config.host,             port=client.config.port,             username=username,             password="",             database=database,         )`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 197

```text
            database=database,
```

Set `raw` from `clickhouse_connect.get_client(             host=client.config.host,             port=client.config.port,             username=username,             password="",             database=database,         )`. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 198

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 199

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 200

```text
            with pytest.raises(DatabaseError):
```

Enter resource context `pytest.raises(DatabaseError)` and run its cleanup on exit. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 201

```text
                raw.command("INSERT INTO documents (tenant_id) VALUES ('demo')")
```

Evaluate `raw.command("INSERT INTO documents (tenant_id) VALUES ('demo')")` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 202

```text
        finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 203

```text
            raw.close()
```

Evaluate `raw.close()` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 204

```text
    finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

### Line 205

```text
        client.command(f"DROP USER {username}")
```

Evaluate `client.command(f"DROP USER {username}")` for its documented operation or side effect. Within `test_database_denies_unprivileged_write_and_cross_tenant_reads`.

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
def test_real_read_timeout_is_bounded_and_redacted(client: FabricClient) -> None:
```

Define `test_real_read_timeout_is_bounded_and_redacted(client: FabricClient)` with return type `None`.

### Line 209

```text
    scoped_config = client.config.model_copy(
```

Set `scoped_config` from `client.config.model_copy(         update={"timeout": 1, "connect_timeout": 1, "read_retries": 0}     )`. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 210

```text
        update={"timeout": 1, "connect_timeout": 1, "read_retries": 0}
```

Set `scoped_config` from `client.config.model_copy(         update={"timeout": 1, "connect_timeout": 1, "read_retries": 0}     )`. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 211

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 212

```text
    with FabricClient(scoped_config) as bounded:
```

Enter resource context `FabricClient(scoped_config)` and run its cleanup on exit. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 213

```text
        started = time.monotonic()
```

Set `started` from `time.monotonic()`. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 214

```text
        with pytest.raises(QueryError) as failure:
```

Enter resource context `pytest.raises(QueryError)` and run its cleanup on exit. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 215

```text
            bounded.query("SELECT sleep(2)")
```

Evaluate `bounded.query("SELECT sleep(2)")` for its documented operation or side effect. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 216

```text
        elapsed = time.monotonic() - started
```

Set `elapsed` from `time.monotonic() - started`. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 217

```text
    assert elapsed < 5, f"one-second read budget exceeded bounded failure window: {elapsed:.2f}s"
```

Require `elapsed < 5`; a false result fails this assertion. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 218

```text
    assert failure.value.query_id
```

Require `failure.value.query_id`; a false result fails this assertion. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 219

```text
    assert "sleep" not in str(failure.value)
```

Require `"sleep" not in str(failure.value)`; a false result fails this assertion. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 220

```text
    assert "SELECT" not in str(failure.value)
```

Require `"SELECT" not in str(failure.value)`; a false result fails this assertion. Within `test_real_read_timeout_is_bounded_and_redacted`.

### Line 221

```text

```

Separate logical steps without changing execution.

### Line 222

```text

```

Separate logical steps without changing execution.

### Line 223

```text
def test_unavailable_reserved_endpoint_has_bounded_safe_failure() -> None:
```

Define `test_unavailable_reserved_endpoint_has_bounded_safe_failure()` with return type `None`.

### Line 224

```text
    # Reserving without listen prevents accidental contact with an unrelated local service.
```

Record the implementation rationale or boundary: Reserving without listen prevents accidental contact with an unrelated local service.

### Line 225

```text
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as reserved:
```

Enter resource context `socket.socket(socket.AF_INET, socket.SOCK_STREAM)` and run its cleanup on exit. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 226

```text
        reserved.bind(("127.0.0.1", 0))
```

Evaluate `reserved.bind(("127.0.0.1", 0))` for its documented operation or side effect. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 227

```text
        port = reserved.getsockname()[1]
```

Set `port` from `reserved.getsockname()&#91;1&#93;`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 228

```text
        config = FabricConfig.from_env().model_copy(
```

Set `config` from `FabricConfig.from_env().model_copy(             update={                 "host": "127.0.0.1",                 "port": port,                 "database": "default",                 "connect_timeout": 1,                 "timeout": 1,                 "read_retries": 0,             }         )`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 229

```text
            update={
```

Set `config` from `FabricConfig.from_env().model_copy(             update={                 "host": "127.0.0.1",                 "port": port,                 "database": "default",                 "connect_timeout": 1,                 "timeout": 1,                 "read_retries": 0,             }         )`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 230

```text
                "host": "127.0.0.1",
```

Set `config` from `FabricConfig.from_env().model_copy(             update={                 "host": "127.0.0.1",                 "port": port,                 "database": "default",                 "connect_timeout": 1,                 "timeout": 1,                 "read_retries": 0,             }         )`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 231

```text
                "port": port,
```

Set `config` from `FabricConfig.from_env().model_copy(             update={                 "host": "127.0.0.1",                 "port": port,                 "database": "default",                 "connect_timeout": 1,                 "timeout": 1,                 "read_retries": 0,             }         )`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 232

```text
                "database": "default",
```

Set `config` from `FabricConfig.from_env().model_copy(             update={                 "host": "127.0.0.1",                 "port": port,                 "database": "default",                 "connect_timeout": 1,                 "timeout": 1,                 "read_retries": 0,             }         )`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 233

```text
                "connect_timeout": 1,
```

Set `config` from `FabricConfig.from_env().model_copy(             update={                 "host": "127.0.0.1",                 "port": port,                 "database": "default",                 "connect_timeout": 1,                 "timeout": 1,                 "read_retries": 0,             }         )`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 234

```text
                "timeout": 1,
```

Set `config` from `FabricConfig.from_env().model_copy(             update={                 "host": "127.0.0.1",                 "port": port,                 "database": "default",                 "connect_timeout": 1,                 "timeout": 1,                 "read_retries": 0,             }         )`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 235

```text
                "read_retries": 0,
```

Set `config` from `FabricConfig.from_env().model_copy(             update={                 "host": "127.0.0.1",                 "port": port,                 "database": "default",                 "connect_timeout": 1,                 "timeout": 1,                 "read_retries": 0,             }         )`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 236

```text
            }
```

Close the multi-line expression for the surrounding statement. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 237

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 238

```text
        started = time.monotonic()
```

Set `started` from `time.monotonic()`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 239

```text
        with pytest.raises(QueryError) as failure:
```

Enter resource context `pytest.raises(QueryError)` and run its cleanup on exit. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 240

```text
            FabricClient(config)
```

Evaluate `FabricClient(config)` for its documented operation or side effect. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 241

```text
        elapsed = time.monotonic() - started
```

Set `elapsed` from `time.monotonic() - started`. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 242

```text
    assert elapsed < 5, f"unavailable endpoint exceeded bounded failure window: {elapsed:.2f}s"
```

Require `elapsed < 5`; a false result fails this assertion. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 243

```text
    assert str(failure.value) == "database connection failed"
```

Require `str(failure.value) == "database connection failed"`; a false result fails this assertion. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.

### Line 244

```text
    assert str(port) not in str(failure.value)
```

Require `str(port) not in str(failure.value)`; a false result fails this assertion. Within `test_unavailable_reserved_endpoint_has_bounded_safe_failure`.
