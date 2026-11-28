# `src/ai_fabric/client.py`

Generated; edit the source or generator, then regenerate.

Purpose: typed database transport and resource ownership.

SHA-256: `705ecc332cfa5d3304aa1e70000f28c7cd2f4d9946c7da6f3d12fa950c2ac0c2` · 317 source lines.

[Source](../../../../src/ai_fabric/client.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Synchronous facade with explicit scope, bounded writes, and safe read retries."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import math
```

Load dependencies: `math`. At module initialization.

### Line 4

```text
import random
```

Load dependencies: `random`. At module initialization.

### Line 5

```text
import time
```

Load dependencies: `time`. At module initialization.

### Line 6

```text
from collections.abc import Iterable, Sequence
```

Import `Iterable, Sequence` from `collections.abc`. At module initialization.

### Line 7

```text
from datetime import UTC, datetime
```

Import `UTC, datetime` from `datetime`. At module initialization.

### Line 8

```text
from typing import Any, Self
```

Import `Any, Self` from `typing`. At module initialization.

### Line 9

```text
from uuid import uuid4
```

Import `uuid4` from `uuid`. At module initialization.

### Line 10

```text

```

Separate logical steps without changing execution.

### Line 11

```text
import clickhouse_connect
```

Load dependencies: `clickhouse_connect`. At module initialization.

### Line 12

```text
from clickhouse_connect.driver.exceptions import OperationalError
```

Import `OperationalError` from `clickhouse_connect.driver.exceptions`. At module initialization.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text
from ai_fabric.config import FabricConfig, identifier
```

Import `FabricConfig, identifier` from `ai_fabric.config`. At module initialization.

### Line 15

```text
from ai_fabric.errors import AmbiguousWriteError, ClosedError, QueryError, TenantError
```

Import `AmbiguousWriteError, ClosedError, QueryError, TenantError` from `ai_fabric.errors`. At module initialization.

### Line 16

```text
from ai_fabric.schema import statements
```

Import `statements` from `ai_fabric.schema`. At module initialization.

### Line 17

```text
from ai_fabric.telemetry import batch_rows, operation
```

Import `batch_rows, operation` from `ai_fabric.telemetry`. At module initialization.

### Line 18

```text
from ai_fabric.types import (
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 19

```text
    Document,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 20

```text
    FeatureEvent,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 21

```text
    FeatureValue,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 22

```text
    InsertReceipt,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 23

```text
    QueryResult,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 24

```text
    SearchHit,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 25

```text
)
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 26

```text

```

Separate logical steps without changing execution.

### Line 27

```text

```

Separate logical steps without changing execution.

### Line 28

```text
class FabricClient:
```

Define `FabricClient` with base contract `object`.

### Line 29

```text
    """Trusted SQL SDK. HTTP users receive constrained domain endpoints instead."""
```

Document the purpose and behavior of `FabricClient`.

### Line 30

```text

```

Separate logical steps without changing execution.

### Line 31

```text
    def __init__(self, config: FabricConfig, *, transport: Any = None) -> None:
```

Define `__init__(self, config: FabricConfig, *, transport: Any=None)` with return type `None`.

### Line 32

```text
        self.config = config
```

Set `self.config` from `config`. Within `__init__`.

### Line 33

```text
        self._closed = False
```

Set `self._closed` from `False`. Within `__init__`.

### Line 34

```text
        try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `__init__`.

### Line 35

```text
            self._transport = transport or clickhouse_connect.get_client(
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 36

```text
                host=config.host,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 37

```text
                port=config.port,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 38

```text
                username=config.username,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 39

```text
                password=config.password.get_secret_value(),
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 40

```text
                database=config.database,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 41

```text
                secure=config.secure,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 42

```text
                verify=True,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 43

```text
                connect_timeout=config.connect_timeout,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 44

```text
                send_receive_timeout=config.timeout,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 45

```text
                query_retries=0,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 46

```text
                autogenerate_session_id=False,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 47

```text
                settings={
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 48

```text
                    "max_execution_time": config.timeout,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 49

```text
                    "async_insert": 0,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 50

```text
                    "max_threads": config.max_query_threads,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 51

```text
                    "max_insert_threads": 1,
```

Set `self._transport` from `transport or clickhouse_connect.get_client(                 host=config.host,                 port=config.port,                 username=config.username,                 password=config.password.get_secret_value(),                 database=config.database,                 secure=config.secure,                 verify=True,                 connect_timeout=config.connect_timeout,                 send_receive_timeout=config.timeout,                 query_retries=0,                 autogenerate_session_id=False,                 settings={                     "max_execution_time": config.timeout,                     "async_insert": 0,                     "max_threads": config.max_query_threads,                     "max_insert_threads": 1,                 },             )`. Within `__init__`.

### Line 52

```text
                },
```

Close the multi-line expression for the surrounding statement. Within `__init__`.

### Line 53

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `__init__`.

### Line 54

```text
        except Exception:
```

Handle `Exception` failures in the bounded recovery path. Within `__init__`.

### Line 55

```text
            raise QueryError("database connection failed") from None
```

Stop this path with `QueryError("database connection failed")`; preserve the failure rather than reporting success. Within `__init__`.

### Line 56

```text

```

Separate logical steps without changing execution.

### Line 57

```text
    def __enter__(self) -> Self:
```

Define `__enter__(self)` with return type `Self`.

### Line 58

```text
        self._ensure_open()
```

Evaluate `self._ensure_open()` for its documented operation or side effect. Within `__enter__`.

### Line 59

```text
        return self
```

Return `self` to the caller. Within `__enter__`.

### Line 60

```text

```

Separate logical steps without changing execution.

### Line 61

```text
    def __exit__(self, *_: object) -> None:
```

Define `__exit__(self, *_: object)` with return type `None`.

### Line 62

```text
        self.close()
```

Evaluate `self.close()` for its documented operation or side effect. Within `__exit__`.

### Line 63

```text

```

Separate logical steps without changing execution.

### Line 64

```text
    def _ensure_open(self) -> None:
```

Define `_ensure_open(self)` with return type `None`.

### Line 65

```text
        if self._closed:
```

Select the branch using `self._closed`. Within `_ensure_open`.

### Line 66

```text
            raise ClosedError("client is closed")
```

Stop this path with `ClosedError("client is closed")`; preserve the failure rather than reporting success. Within `_ensure_open`.

### Line 67

```text

```

Separate logical steps without changing execution.

### Line 68

```text
    def close(self) -> None:
```

Define `close(self)` with return type `None`.

### Line 69

```text
        if not self._closed:
```

Select the branch using `not self._closed`. Within `close`.

### Line 70

```text
            self._closed = True
```

Set `self._closed` from `True`. Within `close`.

### Line 71

```text
            self._transport.close()
```

Evaluate `self._transport.close()` for its documented operation or side effect. Within `close`.

### Line 72

```text

```

Separate logical steps without changing execution.

### Line 73

```text
    def query(self, sql: str, parameters: dict[str, Any] | None = None) -> QueryResult:
```

Define `query(self, sql: str, parameters: dict&#91;str, Any&#93; | None=None)` with return type `QueryResult`.

### Line 74

```text
        """Execute a read; administrative statements use command(), never read retries."""
```

Document the purpose and behavior of `query`.

### Line 75

```text
        self._ensure_open()
```

Evaluate `self._ensure_open()` for its documented operation or side effect. Within `query`.

### Line 76

```text
        if not sql.lstrip().upper().startswith(("SELECT ", "SELECT\n", "EXPLAIN ")):
```

Select the branch using `not sql.lstrip().upper().startswith(("SELECT ", "SELECT\n", "EXPLAIN "))`. Within `query`.

### Line 77

```text
            raise ValueError("query accepts read statements; use command for administrative SQL")
```

Stop this path with `ValueError("query accepts read statements; use command for administrative SQL")`; preserve the failure rather than reporting success. Within `query`.

### Line 78

```text
        query_id = str(uuid4())
```

Set `query_id` from `str(uuid4())`. Within `query`.

### Line 79

```text
        deadline = time.monotonic() + self.config.timeout
```

Set `deadline` from `time.monotonic() + self.config.timeout`. Within `query`.

### Line 80

```text
        with operation("query"):
```

Enter resource context `operation("query")` and run its cleanup on exit. Within `query`.

### Line 81

```text
            for attempt in range(self.config.read_retries + 1):
```

Process each `attempt` from `range(self.config.read_retries + 1)`. Within `query`.

### Line 82

```text
                try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `query`.

### Line 83

```text
                    result = self._transport.query(
```

Set `result` from `self._transport.query(                         sql,                         parameters=parameters,                         tz_mode="aware",                         settings={                             "query_id": query_id,                             "max_execution_time": max(1, int(deadline - time.monotonic())),                         },                     )`. Within `query`.

### Line 84

```text
                        sql,
```

Set `result` from `self._transport.query(                         sql,                         parameters=parameters,                         tz_mode="aware",                         settings={                             "query_id": query_id,                             "max_execution_time": max(1, int(deadline - time.monotonic())),                         },                     )`. Within `query`.

### Line 85

```text
                        parameters=parameters,
```

Set `result` from `self._transport.query(                         sql,                         parameters=parameters,                         tz_mode="aware",                         settings={                             "query_id": query_id,                             "max_execution_time": max(1, int(deadline - time.monotonic())),                         },                     )`. Within `query`.

### Line 86

```text
                        tz_mode="aware",
```

Set `result` from `self._transport.query(                         sql,                         parameters=parameters,                         tz_mode="aware",                         settings={                             "query_id": query_id,                             "max_execution_time": max(1, int(deadline - time.monotonic())),                         },                     )`. Within `query`.

### Line 87

```text
                        settings={
```

Set `result` from `self._transport.query(                         sql,                         parameters=parameters,                         tz_mode="aware",                         settings={                             "query_id": query_id,                             "max_execution_time": max(1, int(deadline - time.monotonic())),                         },                     )`. Within `query`.

### Line 88

```text
                            "query_id": query_id,
```

Set `result` from `self._transport.query(                         sql,                         parameters=parameters,                         tz_mode="aware",                         settings={                             "query_id": query_id,                             "max_execution_time": max(1, int(deadline - time.monotonic())),                         },                     )`. Within `query`.

### Line 89

```text
                            "max_execution_time": max(1, int(deadline - time.monotonic())),
```

Set `result` from `self._transport.query(                         sql,                         parameters=parameters,                         tz_mode="aware",                         settings={                             "query_id": query_id,                             "max_execution_time": max(1, int(deadline - time.monotonic())),                         },                     )`. Within `query`.

### Line 90

```text
                        },
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 91

```text
                    )
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 92

```text
                    return QueryResult(
```

Return `QueryResult(                         columns=tuple(result.column_names),                         rows=tuple(tuple(row) for row in result.result_rows),                         query_id=query_id,                     )` to the caller. Within `query`.

### Line 93

```text
                        columns=tuple(result.column_names),
```

Return `QueryResult(                         columns=tuple(result.column_names),                         rows=tuple(tuple(row) for row in result.result_rows),                         query_id=query_id,                     )` to the caller. Within `query`.

### Line 94

```text
                        rows=tuple(tuple(row) for row in result.result_rows),
```

Return `QueryResult(                         columns=tuple(result.column_names),                         rows=tuple(tuple(row) for row in result.result_rows),                         query_id=query_id,                     )` to the caller. Within `query`.

### Line 95

```text
                        query_id=query_id,
```

Return `QueryResult(                         columns=tuple(result.column_names),                         rows=tuple(tuple(row) for row in result.result_rows),                         query_id=query_id,                     )` to the caller. Within `query`.

### Line 96

```text
                    )
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 97

```text
                except (OperationalError, ConnectionError, TimeoutError):
```

Handle `(OperationalError, ConnectionError, TimeoutError)` failures in the bounded recovery path. Within `query`.

### Line 98

```text
                    remaining = deadline - time.monotonic()
```

Set `remaining` from `deadline - time.monotonic()`. Within `query`.

### Line 99

```text
                    delay = min(
```

Set `delay` from `min(                         0.1 * 2**attempt + random.SystemRandom().uniform(0, 0.05), max(0, remaining)                     )`. Within `query`.

### Line 100

```text
                        0.1 * 2**attempt + random.SystemRandom().uniform(0, 0.05), max(0, remaining)
```

Set `delay` from `min(                         0.1 * 2**attempt + random.SystemRandom().uniform(0, 0.05), max(0, remaining)                     )`. Within `query`.

### Line 101

```text
                    )
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 102

```text
                    if attempt == self.config.read_retries or remaining <= delay:
```

Select the branch using `attempt == self.config.read_retries or remaining <= delay`. Within `query`.

### Line 103

```text
                        raise QueryError(
```

Stop this path with `QueryError(                             "read failed or deadline exceeded", query_id=query_id                         )`; preserve the failure rather than reporting success. Within `query`.

### Line 104

```text
                            "read failed or deadline exceeded", query_id=query_id
```

Stop this path with `QueryError(                             "read failed or deadline exceeded", query_id=query_id                         )`; preserve the failure rather than reporting success. Within `query`.

### Line 105

```text
                        ) from None
```

Close the multi-line expression for the surrounding statement. Within `query`.

### Line 106

```text
                    time.sleep(delay)
```

Evaluate `time.sleep(delay)` for its documented operation or side effect. Within `query`.

### Line 107

```text
                except Exception:
```

Handle `Exception` failures in the bounded recovery path. Within `query`.

### Line 108

```text
                    raise QueryError("read rejected by database", query_id=query_id) from None
```

Stop this path with `QueryError("read rejected by database", query_id=query_id)`; preserve the failure rather than reporting success. Within `query`.

### Line 109

```text
        raise AssertionError("unreachable")
```

Stop this path with `AssertionError("unreachable")`; preserve the failure rather than reporting success. Within `query`.

### Line 110

```text

```

Separate logical steps without changing execution.

### Line 111

```text
    def command(self, sql: str, parameters: dict[str, Any] | None = None) -> None:
```

Define `command(self, sql: str, parameters: dict&#91;str, Any&#93; | None=None)` with return type `None`.

### Line 112

```text
        """Administrative operation with no automatic retry after transmission."""
```

Document the purpose and behavior of `command`.

### Line 113

```text
        self._ensure_open()
```

Evaluate `self._ensure_open()` for its documented operation or side effect. Within `command`.

### Line 114

```text
        query_id = str(uuid4())
```

Set `query_id` from `str(uuid4())`. Within `command`.

### Line 115

```text
        with operation("command"):
```

Enter resource context `operation("command")` and run its cleanup on exit. Within `command`.

### Line 116

```text
            try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `command`.

### Line 117

```text
                self._transport.command(sql, parameters=parameters, settings={"query_id": query_id})
```

Evaluate `self._transport.command(sql, parameters=parameters, settings={"query_id": query_id})` for its documented operation or side effect. Within `command`.

### Line 118

```text
            except Exception:
```

Handle `Exception` failures in the bounded recovery path. Within `command`.

### Line 119

```text
                raise AmbiguousWriteError("command outcome unknown", query_id=query_id) from None
```

Stop this path with `AmbiguousWriteError("command outcome unknown", query_id=query_id)`; preserve the failure rather than reporting success. Within `command`.

### Line 120

```text

```

Separate logical steps without changing execution.

### Line 121

```text
    def initialize_schema(self) -> None:
```

Define `initialize_schema(self)` with return type `None`.

### Line 122

```text
        for sql in statements(self.config.database):
```

Process each `sql` from `statements(self.config.database)`. Within `initialize_schema`.

### Line 123

```text
            self.command(sql)
```

Evaluate `self.command(sql)` for its documented operation or side effect. Within `initialize_schema`.

### Line 124

```text

```

Separate logical steps without changing execution.

### Line 125

```text
    def insert_rows(
```

Define `insert_rows(self, table: str, rows: Iterable&#91;Sequence&#91;Any&#93;&#93;, *, column_names: Sequence&#91;str&#93;)` with return type `InsertReceipt`.

### Line 126

```text
        self, table: str, rows: Iterable[Sequence[Any]], *, column_names: Sequence[str]
```

Define `insert_rows(self, table: str, rows: Iterable&#91;Sequence&#91;Any&#93;&#93;, *, column_names: Sequence&#91;str&#93;)` with return type `InsertReceipt`.

### Line 127

```text
    ) -> InsertReceipt:
```

Close the multi-line expression for the surrounding statement. Within `insert_rows`.

### Line 128

```text
        """Consume only one bounded batch at a time; never automatically replay writes."""
```

Document the purpose and behavior of `insert_rows`.

### Line 129

```text
        self._ensure_open()
```

Evaluate `self._ensure_open()` for its documented operation or side effect. Within `insert_rows`.

### Line 130

```text
        table = identifier(table)
```

Set `table` from `identifier(table)`. Within `insert_rows`.

### Line 131

```text
        columns = [identifier(name) for name in column_names]
```

Set `columns` from `&#91;identifier(name) for name in column_names&#93;`. Within `insert_rows`.

### Line 132

```text
        if not columns:
```

Select the branch using `not columns`. Within `insert_rows`.

### Line 133

```text
            raise ValueError("column_names cannot be empty")
```

Stop this path with `ValueError("column_names cannot be empty")`; preserve the failure rather than reporting success. Within `insert_rows`.

### Line 134

```text
        count, batches = 0, 0
```

Set `count, batches` from `0, 0`. Within `insert_rows`.

### Line 135

```text
        query_ids: list[str] = []
```

Declare `query_ids` as `list&#91;str&#93;` with `&#91;&#93;`. Within `insert_rows`.

### Line 136

```text
        batch: list[list[Any]] = []
```

Declare `batch` as `list&#91;list&#91;Any&#93;&#93;` with `&#91;&#93;`. Within `insert_rows`.

### Line 137

```text

```

Separate logical steps without changing execution.

### Line 138

```text
        def flush() -> None:
```

Define `flush()` with return type `None`.

### Line 139

```text
            nonlocal count, batches
```

Complete `Nonlocal` syntax in the surrounding operation. Within `flush`.

### Line 140

```text
            query_id = str(uuid4())
```

Set `query_id` from `str(uuid4())`. Within `flush`.

### Line 141

```text
            try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `flush`.

### Line 142

```text
                with operation("insert"):
```

Enter resource context `operation("insert")` and run its cleanup on exit. Within `flush`.

### Line 143

```text
                    self._transport.insert(
```

Evaluate `self._transport.insert(                         table,                         batch,                         column_names=columns,                         settings={"query_id": query_id, "async_insert": 0},                     )` for its documented operation or side effect. Within `flush`.

### Line 144

```text
                        table,
```

Evaluate `self._transport.insert(                         table,                         batch,                         column_names=columns,                         settings={"query_id": query_id, "async_insert": 0},                     )` for its documented operation or side effect. Within `flush`.

### Line 145

```text
                        batch,
```

Evaluate `self._transport.insert(                         table,                         batch,                         column_names=columns,                         settings={"query_id": query_id, "async_insert": 0},                     )` for its documented operation or side effect. Within `flush`.

### Line 146

```text
                        column_names=columns,
```

Evaluate `self._transport.insert(                         table,                         batch,                         column_names=columns,                         settings={"query_id": query_id, "async_insert": 0},                     )` for its documented operation or side effect. Within `flush`.

### Line 147

```text
                        settings={"query_id": query_id, "async_insert": 0},
```

Evaluate `self._transport.insert(                         table,                         batch,                         column_names=columns,                         settings={"query_id": query_id, "async_insert": 0},                     )` for its documented operation or side effect. Within `flush`.

### Line 148

```text
                    )
```

Close the multi-line expression for the surrounding statement. Within `flush`.

### Line 149

```text
            except Exception:
```

Handle `Exception` failures in the bounded recovery path. Within `flush`.

### Line 150

```text
                raise AmbiguousWriteError(
```

Stop this path with `AmbiguousWriteError(                     f"batch outcome unknown; {count} earlier rows acknowledged", query_id=query_id                 )`; preserve the failure rather than reporting success. Within `flush`.

### Line 151

```text
                    f"batch outcome unknown; {count} earlier rows acknowledged", query_id=query_id
```

Stop this path with `AmbiguousWriteError(                     f"batch outcome unknown; {count} earlier rows acknowledged", query_id=query_id                 )`; preserve the failure rather than reporting success. Within `flush`.

### Line 152

```text
                ) from None
```

Close the multi-line expression for the surrounding statement. Within `flush`.

### Line 153

```text
            count += len(batch)
```

Update `count` using `Add` and `len(batch)`. Within `flush`.

### Line 154

```text
            batches += 1
```

Update `batches` using `Add` and `1`. Within `flush`.

### Line 155

```text
            query_ids.append(query_id)
```

Evaluate `query_ids.append(query_id)` for its documented operation or side effect. Within `flush`.

### Line 156

```text
            batch_rows.record(len(batch))
```

Evaluate `batch_rows.record(len(batch))` for its documented operation or side effect. Within `flush`.

### Line 157

```text
            batch.clear()
```

Evaluate `batch.clear()` for its documented operation or side effect. Within `flush`.

### Line 158

```text

```

Separate logical steps without changing execution.

### Line 159

```text
        for row in rows:
```

Process each `row` from `rows`. Within `insert_rows`.

### Line 160

```text
            if len(row) != len(columns):
```

Select the branch using `len(row) != len(columns)`. Within `insert_rows`.

### Line 161

```text
                raise ValueError(f"row width mismatch; {count} earlier rows acknowledged")
```

Stop this path with `ValueError(f"row width mismatch; {count} earlier rows acknowledged")`; preserve the failure rather than reporting success. Within `insert_rows`.

### Line 162

```text
            batch.append(list(row))
```

Evaluate `batch.append(list(row))` for its documented operation or side effect. Within `insert_rows`.

### Line 163

```text
            if len(batch) == self.config.batch_size:
```

Select the branch using `len(batch) == self.config.batch_size`. Within `insert_rows`.

### Line 164

```text
                flush()
```

Evaluate `flush()` for its documented operation or side effect. Within `insert_rows`.

### Line 165

```text
        if batch:
```

Select the branch using `batch`. Within `insert_rows`.

### Line 166

```text
            flush()
```

Evaluate `flush()` for its documented operation or side effect. Within `insert_rows`.

### Line 167

```text
        return InsertReceipt(rows=count, batches=batches, query_ids=tuple(query_ids))
```

Return `InsertReceipt(rows=count, batches=batches, query_ids=tuple(query_ids))` to the caller. Within `insert_rows`.

### Line 168

```text

```

Separate logical steps without changing execution.

### Line 169

```text
    def insert_dataframe(self, table: str, dataframe: Any) -> InsertReceipt:
```

Define `insert_dataframe(self, table: str, dataframe: Any)` with return type `InsertReceipt`.

### Line 170

```text
        # Object conversion preserves SQL NULL rather than sending NaN/NaT as values.
```

Record the implementation rationale or boundary: Object conversion preserves SQL NULL rather than sending NaN/NaT as values.

### Line 171

```text
        import pandas as pd
```

Load dependencies: `pandas`. Within `insert_dataframe`.

### Line 172

```text

```

Separate logical steps without changing execution.

### Line 173

```text
        frame = dataframe.astype(object).where(pd.notna(dataframe), None)
```

Set `frame` from `dataframe.astype(object).where(pd.notna(dataframe), None)`. Within `insert_dataframe`.

### Line 174

```text
        return self.insert_rows(
```

Return `self.insert_rows(             table, frame.itertuples(index=False, name=None), column_names=list(frame.columns)         )` to the caller. Within `insert_dataframe`.

### Line 175

```text
            table, frame.itertuples(index=False, name=None), column_names=list(frame.columns)
```

Return `self.insert_rows(             table, frame.itertuples(index=False, name=None), column_names=list(frame.columns)         )` to the caller. Within `insert_dataframe`.

### Line 176

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `insert_dataframe`.

### Line 177

```text

```

Separate logical steps without changing execution.

### Line 178

```text
    def insert_numpy(self, table: str, array: Any, *, column_names: Sequence[str]) -> InsertReceipt:
```

Define `insert_numpy(self, table: str, array: Any, *, column_names: Sequence&#91;str&#93;)` with return type `InsertReceipt`.

### Line 179

```text
        if array.ndim != 2:
```

Select the branch using `array.ndim != 2`. Within `insert_numpy`.

### Line 180

```text
            raise ValueError("NumPy input must be two-dimensional")
```

Stop this path with `ValueError("NumPy input must be two-dimensional")`; preserve the failure rather than reporting success. Within `insert_numpy`.

### Line 181

```text
        return self.insert_rows(table, array.tolist(), column_names=column_names)
```

Return `self.insert_rows(table, array.tolist(), column_names=column_names)` to the caller. Within `insert_numpy`.

### Line 182

```text

```

Separate logical steps without changing execution.

### Line 183

```text
    def insert_arrow(self, table: str, arrow: Any) -> InsertReceipt:
```

Define `insert_arrow(self, table: str, arrow: Any)` with return type `InsertReceipt`.

### Line 184

```text
        return self.insert_rows(
```

Return `self.insert_rows(             table,             (&#91;row&#91;name&#93; for name in arrow.column_names&#93; for row in arrow.to_pylist()),             column_names=arrow.column_names,         )` to the caller. Within `insert_arrow`.

### Line 185

```text
            table,
```

Return `self.insert_rows(             table,             (&#91;row&#91;name&#93; for name in arrow.column_names&#93; for row in arrow.to_pylist()),             column_names=arrow.column_names,         )` to the caller. Within `insert_arrow`.

### Line 186

```text
            ([row[name] for name in arrow.column_names] for row in arrow.to_pylist()),
```

Return `self.insert_rows(             table,             (&#91;row&#91;name&#93; for name in arrow.column_names&#93; for row in arrow.to_pylist()),             column_names=arrow.column_names,         )` to the caller. Within `insert_arrow`.

### Line 187

```text
            column_names=arrow.column_names,
```

Return `self.insert_rows(             table,             (&#91;row&#91;name&#93; for name in arrow.column_names&#93; for row in arrow.to_pylist()),             column_names=arrow.column_names,         )` to the caller. Within `insert_arrow`.

### Line 188

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `insert_arrow`.

### Line 189

```text

```

Separate logical steps without changing execution.

### Line 190

```text
    def _scope(self, tenant_id: str) -> None:
```

Define `_scope(self, tenant_id: str)` with return type `None`.

### Line 191

```text
        if tenant_id != self.config.tenant_id:
```

Select the branch using `tenant_id != self.config.tenant_id`. Within `_scope`.

### Line 192

```text
            raise TenantError("tenant does not match client scope")
```

Stop this path with `TenantError("tenant does not match client scope")`; preserve the failure rather than reporting success. Within `_scope`.

### Line 193

```text

```

Separate logical steps without changing execution.

### Line 194

```text
    def _vector(self, vector: list[float]) -> None:
```

Define `_vector(self, vector: list&#91;float&#93;)` with return type `None`.

### Line 195

```text
        if len(vector) != self.config.dimensions:
```

Select the branch using `len(vector) != self.config.dimensions`. Within `_vector`.

### Line 196

```text
            raise ValueError("embedding dimension mismatch")
```

Stop this path with `ValueError("embedding dimension mismatch")`; preserve the failure rather than reporting success. Within `_vector`.

### Line 197

```text
        if not all(math.isfinite(x) for x in vector) or not any(vector):
```

Select the branch using `not all(math.isfinite(x) for x in vector) or not any(vector)`. Within `_vector`.

### Line 198

```text
            raise ValueError("embedding must be finite and nonzero")
```

Stop this path with `ValueError("embedding must be finite and nonzero")`; preserve the failure rather than reporting success. Within `_vector`.

### Line 199

```text

```

Separate logical steps without changing execution.

### Line 200

```text
    def insert_documents(self, documents: list[Document]) -> InsertReceipt:
```

Define `insert_documents(self, documents: list&#91;Document&#93;)` with return type `InsertReceipt`.

### Line 201

```text
        for doc in documents:
```

Process each `doc` from `documents`. Within `insert_documents`.

### Line 202

```text
            self._scope(doc.tenant_id)
```

Evaluate `self._scope(doc.tenant_id)` for its documented operation or side effect. Within `insert_documents`.

### Line 203

```text
            self._vector(doc.embedding)
```

Evaluate `self._vector(doc.embedding)` for its documented operation or side effect. Within `insert_documents`.

### Line 204

```text
            if doc.model_version != self.config.model_version:
```

Select the branch using `doc.model_version != self.config.model_version`. Within `insert_documents`.

### Line 205

```text
                raise ValueError("embedding model version mismatch")
```

Stop this path with `ValueError("embedding model version mismatch")`; preserve the failure rather than reporting success. Within `insert_documents`.

### Line 206

```text
        columns = list(Document.model_fields)
```

Set `columns` from `list(Document.model_fields)`. Within `insert_documents`.

### Line 207

```text
        return self.insert_rows(
```

Return `self.insert_rows(             "documents",             (&#91;getattr(doc, name) for name in columns&#93; for doc in documents),             column_names=columns,         )` to the caller. Within `insert_documents`.

### Line 208

```text
            "documents",
```

Return `self.insert_rows(             "documents",             (&#91;getattr(doc, name) for name in columns&#93; for doc in documents),             column_names=columns,         )` to the caller. Within `insert_documents`.

### Line 209

```text
            ([getattr(doc, name) for name in columns] for doc in documents),
```

Return `self.insert_rows(             "documents",             (&#91;getattr(doc, name) for name in columns&#93; for doc in documents),             column_names=columns,         )` to the caller. Within `insert_documents`.

### Line 210

```text
            column_names=columns,
```

Return `self.insert_rows(             "documents",             (&#91;getattr(doc, name) for name in columns&#93; for doc in documents),             column_names=columns,         )` to the caller. Within `insert_documents`.

### Line 211

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `insert_documents`.

### Line 212

```text

```

Separate logical steps without changing execution.

### Line 213

```text
    def search_vectors(
```

Define `search_vectors(self, embedding: list&#91;float&#93;, *, k: int=5, metadata: dict&#91;str, str&#93; | None=None)` with return type `list&#91;SearchHit&#93;`.

### Line 214

```text
        self, embedding: list[float], *, k: int = 5, metadata: dict[str, str] | None = None
```

Define `search_vectors(self, embedding: list&#91;float&#93;, *, k: int=5, metadata: dict&#91;str, str&#93; | None=None)` with return type `list&#91;SearchHit&#93;`.

### Line 215

```text
    ) -> list[SearchHit]:
```

Close the multi-line expression for the surrounding statement. Within `search_vectors`.

### Line 216

```text
        self._vector(embedding)
```

Evaluate `self._vector(embedding)` for its documented operation or side effect. Within `search_vectors`.

### Line 217

```text
        if not 1 <= k <= 100:
```

Select the branch using `not 1 <= k <= 100`. Within `search_vectors`.

### Line 218

```text
            raise ValueError("k must be between 1 and 100")
```

Stop this path with `ValueError("k must be between 1 and 100")`; preserve the failure rather than reporting success. Within `search_vectors`.

### Line 219

```text
        params: dict[str, Any] = {
```

Declare `params` as `dict&#91;str, Any&#93;` with `{             "tenant": self.config.tenant_id,             "model": self.config.model_version,             "vector": embedding,             "k": k,         }`. Within `search_vectors`.

### Line 220

```text
            "tenant": self.config.tenant_id,
```

Declare `params` as `dict&#91;str, Any&#93;` with `{             "tenant": self.config.tenant_id,             "model": self.config.model_version,             "vector": embedding,             "k": k,         }`. Within `search_vectors`.

### Line 221

```text
            "model": self.config.model_version,
```

Declare `params` as `dict&#91;str, Any&#93;` with `{             "tenant": self.config.tenant_id,             "model": self.config.model_version,             "vector": embedding,             "k": k,         }`. Within `search_vectors`.

### Line 222

```text
            "vector": embedding,
```

Declare `params` as `dict&#91;str, Any&#93;` with `{             "tenant": self.config.tenant_id,             "model": self.config.model_version,             "vector": embedding,             "k": k,         }`. Within `search_vectors`.

### Line 223

```text
            "k": k,
```

Declare `params` as `dict&#91;str, Any&#93;` with `{             "tenant": self.config.tenant_id,             "model": self.config.model_version,             "vector": embedding,             "k": k,         }`. Within `search_vectors`.

### Line 224

```text
        }
```

Close the multi-line expression for the surrounding statement. Within `search_vectors`.

### Line 225

```text
        filters = []
```

Set `filters` from `&#91;&#93;`. Within `search_vectors`.

### Line 226

```text
        for index, (key, value) in enumerate((metadata or {}).items()):
```

Process each `index, (key, value)` from `enumerate((metadata or {}).items())`. Within `search_vectors`.

### Line 227

```text
            params[f"key{index}"], params[f"value{index}"] = key, value
```

Set `params&#91;f"key{index}"&#93;, params&#91;f"value{index}"&#93;` from `key, value`. Within `search_vectors`.

### Line 228

```text
            filters.append(f"AND metadata[{{key{index}:String}}] = {{value{index}:String}}")
```

Evaluate `filters.append(f"AND metadata&#91;{{key{index}:String}}&#93; = {{value{index}:String}}")` for its documented operation or side effect. Within `search_vectors`.

### Line 229

```text
        # Only generated placeholder names enter SQL; every filter value is bound.
```

Record the implementation rationale or boundary: Only generated placeholder names enter SQL; every filter value is bound.

### Line 230

```text
        sql = f"""SELECT *, 1 - cosineDistance(embedding, {{vector:Array(Float32)}}) AS score
```

Set `sql` from `f"""SELECT *, 1 - cosineDistance(embedding, {{vector:Array(Float32)}}) AS score         FROM documents FINAL WHERE tenant_id = {{tenant:String}}         AND model_version = {{model:String}} {" ".join(filters)}         ORDER BY score DESC, document_id, chunk_id LIMIT {{k:UInt32}}"""`. Within `search_vectors`.

### Line 231

```text
        FROM documents FINAL WHERE tenant_id = {{tenant:String}}
```

Set `sql` from `f"""SELECT *, 1 - cosineDistance(embedding, {{vector:Array(Float32)}}) AS score         FROM documents FINAL WHERE tenant_id = {{tenant:String}}         AND model_version = {{model:String}} {" ".join(filters)}         ORDER BY score DESC, document_id, chunk_id LIMIT {{k:UInt32}}"""`. Within `search_vectors`.

### Line 232

```text
        AND model_version = {{model:String}} {" ".join(filters)}
```

Set `sql` from `f"""SELECT *, 1 - cosineDistance(embedding, {{vector:Array(Float32)}}) AS score         FROM documents FINAL WHERE tenant_id = {{tenant:String}}         AND model_version = {{model:String}} {" ".join(filters)}         ORDER BY score DESC, document_id, chunk_id LIMIT {{k:UInt32}}"""`. Within `search_vectors`.

### Line 233

```text
        ORDER BY score DESC, document_id, chunk_id LIMIT {{k:UInt32}}"""  # noqa: S608 -- placeholders only; values bound
```

Set `sql` from `f"""SELECT *, 1 - cosineDistance(embedding, {{vector:Array(Float32)}}) AS score         FROM documents FINAL WHERE tenant_id = {{tenant:String}}         AND model_version = {{model:String}} {" ".join(filters)}         ORDER BY score DESC, document_id, chunk_id LIMIT {{k:UInt32}}"""`. Within `search_vectors`.

### Line 234

```text
        return [
```

Return `&#91;             SearchHit(                 document=Document.model_validate(                     {key: value for key, value in row.items() if key != "score"}                 ),                 score=row&#91;"score"&#93;,             )             for row in self.query(sql, params).dictionaries()         &#93;` to the caller. Within `search_vectors`.

### Line 235

```text
            SearchHit(
```

Return `&#91;             SearchHit(                 document=Document.model_validate(                     {key: value for key, value in row.items() if key != "score"}                 ),                 score=row&#91;"score"&#93;,             )             for row in self.query(sql, params).dictionaries()         &#93;` to the caller. Within `search_vectors`.

### Line 236

```text
                document=Document.model_validate(
```

Return `&#91;             SearchHit(                 document=Document.model_validate(                     {key: value for key, value in row.items() if key != "score"}                 ),                 score=row&#91;"score"&#93;,             )             for row in self.query(sql, params).dictionaries()         &#93;` to the caller. Within `search_vectors`.

### Line 237

```text
                    {key: value for key, value in row.items() if key != "score"}
```

Return `&#91;             SearchHit(                 document=Document.model_validate(                     {key: value for key, value in row.items() if key != "score"}                 ),                 score=row&#91;"score"&#93;,             )             for row in self.query(sql, params).dictionaries()         &#93;` to the caller. Within `search_vectors`.

### Line 238

```text
                ),
```

Close the multi-line expression for the surrounding statement. Within `search_vectors`.

### Line 239

```text
                score=row["score"],
```

Return `&#91;             SearchHit(                 document=Document.model_validate(                     {key: value for key, value in row.items() if key != "score"}                 ),                 score=row&#91;"score"&#93;,             )             for row in self.query(sql, params).dictionaries()         &#93;` to the caller. Within `search_vectors`.

### Line 240

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `search_vectors`.

### Line 241

```text
            for row in self.query(sql, params).dictionaries()
```

Return `&#91;             SearchHit(                 document=Document.model_validate(                     {key: value for key, value in row.items() if key != "score"}                 ),                 score=row&#91;"score"&#93;,             )             for row in self.query(sql, params).dictionaries()         &#93;` to the caller. Within `search_vectors`.

### Line 242

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `search_vectors`.

### Line 243

```text

```

Separate logical steps without changing execution.

### Line 244

```text
    def delete_documents(self, document_ids: list[str]) -> None:
```

Define `delete_documents(self, document_ids: list&#91;str&#93;)` with return type `None`.

### Line 245

```text
        if document_ids:
```

Select the branch using `document_ids`. Within `delete_documents`.

### Line 246

```text
            self.command(
```

Evaluate `self.command(                 "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "                 "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "                 "SETTINGS mutations_sync=1",                 {                     "tenant": self.config.tenant_id,                     "model": self.config.model_version,                     "ids": document_ids,                 },             )` for its documented operation or side effect. Within `delete_documents`.

### Line 247

```text
                "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "
```

Evaluate `self.command(                 "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "                 "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "                 "SETTINGS mutations_sync=1",                 {                     "tenant": self.config.tenant_id,                     "model": self.config.model_version,                     "ids": document_ids,                 },             )` for its documented operation or side effect. Within `delete_documents`.

### Line 248

```text
                "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "
```

Evaluate `self.command(                 "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "                 "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "                 "SETTINGS mutations_sync=1",                 {                     "tenant": self.config.tenant_id,                     "model": self.config.model_version,                     "ids": document_ids,                 },             )` for its documented operation or side effect. Within `delete_documents`.

### Line 249

```text
                "SETTINGS mutations_sync=1",
```

Evaluate `self.command(                 "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "                 "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "                 "SETTINGS mutations_sync=1",                 {                     "tenant": self.config.tenant_id,                     "model": self.config.model_version,                     "ids": document_ids,                 },             )` for its documented operation or side effect. Within `delete_documents`.

### Line 250

```text
                {
```

Evaluate `self.command(                 "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "                 "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "                 "SETTINGS mutations_sync=1",                 {                     "tenant": self.config.tenant_id,                     "model": self.config.model_version,                     "ids": document_ids,                 },             )` for its documented operation or side effect. Within `delete_documents`.

### Line 251

```text
                    "tenant": self.config.tenant_id,
```

Evaluate `self.command(                 "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "                 "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "                 "SETTINGS mutations_sync=1",                 {                     "tenant": self.config.tenant_id,                     "model": self.config.model_version,                     "ids": document_ids,                 },             )` for its documented operation or side effect. Within `delete_documents`.

### Line 252

```text
                    "model": self.config.model_version,
```

Evaluate `self.command(                 "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "                 "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "                 "SETTINGS mutations_sync=1",                 {                     "tenant": self.config.tenant_id,                     "model": self.config.model_version,                     "ids": document_ids,                 },             )` for its documented operation or side effect. Within `delete_documents`.

### Line 253

```text
                    "ids": document_ids,
```

Evaluate `self.command(                 "ALTER TABLE documents DELETE WHERE tenant_id = {tenant:String} "                 "AND model_version = {model:String} AND document_id IN {ids:Array(String)} "                 "SETTINGS mutations_sync=1",                 {                     "tenant": self.config.tenant_id,                     "model": self.config.model_version,                     "ids": document_ids,                 },             )` for its documented operation or side effect. Within `delete_documents`.

### Line 254

```text
                },
```

Close the multi-line expression for the surrounding statement. Within `delete_documents`.

### Line 255

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `delete_documents`.

### Line 256

```text

```

Separate logical steps without changing execution.

### Line 257

```text
    def insert_features(self, events: list[FeatureEvent]) -> InsertReceipt:
```

Define `insert_features(self, events: list&#91;FeatureEvent&#93;)` with return type `InsertReceipt`.

### Line 258

```text
        for event in events:
```

Process each `event` from `events`. Within `insert_features`.

### Line 259

```text
            self._scope(event.tenant_id)
```

Evaluate `self._scope(event.tenant_id)` for its documented operation or side effect. Within `insert_features`.

### Line 260

```text
        columns = list(FeatureEvent.model_fields)
```

Set `columns` from `list(FeatureEvent.model_fields)`. Within `insert_features`.

### Line 261

```text
        return self.insert_rows(
```

Return `self.insert_rows(             "feature_events",             (&#91;getattr(event, name) for name in columns&#93; for event in events),             column_names=columns,         )` to the caller. Within `insert_features`.

### Line 262

```text
            "feature_events",
```

Return `self.insert_rows(             "feature_events",             (&#91;getattr(event, name) for name in columns&#93; for event in events),             column_names=columns,         )` to the caller. Within `insert_features`.

### Line 263

```text
            ([getattr(event, name) for name in columns] for event in events),
```

Return `self.insert_rows(             "feature_events",             (&#91;getattr(event, name) for name in columns&#93; for event in events),             column_names=columns,         )` to the caller. Within `insert_features`.

### Line 264

```text
            column_names=columns,
```

Return `self.insert_rows(             "feature_events",             (&#91;getattr(event, name) for name in columns&#93; for event in events),             column_names=columns,         )` to the caller. Within `insert_features`.

### Line 265

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `insert_features`.

### Line 266

```text

```

Separate logical steps without changing execution.

### Line 267

```text
    def get_features_as_of(
```

Define `get_features_as_of(self, entity_id: str, names: list&#91;str&#93;, *, at: datetime, available_at: datetime | None=None, max_age_seconds: float | None=None)` with return type `list&#91;FeatureValue&#93;`.

### Line 268

```text
        self,
```

Define `get_features_as_of(self, entity_id: str, names: list&#91;str&#93;, *, at: datetime, available_at: datetime | None=None, max_age_seconds: float | None=None)` with return type `list&#91;FeatureValue&#93;`.

### Line 269

```text
        entity_id: str,
```

Define `get_features_as_of(self, entity_id: str, names: list&#91;str&#93;, *, at: datetime, available_at: datetime | None=None, max_age_seconds: float | None=None)` with return type `list&#91;FeatureValue&#93;`.

### Line 270

```text
        names: list[str],
```

Define `get_features_as_of(self, entity_id: str, names: list&#91;str&#93;, *, at: datetime, available_at: datetime | None=None, max_age_seconds: float | None=None)` with return type `list&#91;FeatureValue&#93;`.

### Line 271

```text
        *,
```

Define `get_features_as_of(self, entity_id: str, names: list&#91;str&#93;, *, at: datetime, available_at: datetime | None=None, max_age_seconds: float | None=None)` with return type `list&#91;FeatureValue&#93;`.

### Line 272

```text
        at: datetime,
```

Define `get_features_as_of(self, entity_id: str, names: list&#91;str&#93;, *, at: datetime, available_at: datetime | None=None, max_age_seconds: float | None=None)` with return type `list&#91;FeatureValue&#93;`.

### Line 273

```text
        available_at: datetime | None = None,
```

Define `get_features_as_of(self, entity_id: str, names: list&#91;str&#93;, *, at: datetime, available_at: datetime | None=None, max_age_seconds: float | None=None)` with return type `list&#91;FeatureValue&#93;`.

### Line 274

```text
        max_age_seconds: float | None = None,
```

Define `get_features_as_of(self, entity_id: str, names: list&#91;str&#93;, *, at: datetime, available_at: datetime | None=None, max_age_seconds: float | None=None)` with return type `list&#91;FeatureValue&#93;`.

### Line 275

```text
    ) -> list[FeatureValue]:
```

Close the multi-line expression for the surrounding statement. Within `get_features_as_of`.

### Line 276

```text
        cutoff = available_at or at
```

Set `cutoff` from `available_at or at`. Within `get_features_as_of`.

### Line 277

```text
        if at.tzinfo is None or cutoff.tzinfo is None:
```

Select the branch using `at.tzinfo is None or cutoff.tzinfo is None`. Within `get_features_as_of`.

### Line 278

```text
            raise ValueError("cutoffs require timezones")
```

Stop this path with `ValueError("cutoffs require timezones")`; preserve the failure rather than reporting success. Within `get_features_as_of`.

### Line 279

```text
        if max_age_seconds is not None and max_age_seconds < 0:
```

Select the branch using `max_age_seconds is not None and max_age_seconds < 0`. Within `get_features_as_of`.

### Line 280

```text
            raise ValueError("max_age_seconds cannot be negative")
```

Stop this path with `ValueError("max_age_seconds cannot be negative")`; preserve the failure rather than reporting success. Within `get_features_as_of`.

### Line 281

```text
        sql = """SELECT feature_name, value, event_time, available_at FROM feature_events FINAL
```

Set `sql` from `"""SELECT feature_name, value, event_time, available_at FROM feature_events FINAL         WHERE tenant_id = {tenant:String} AND entity_id = {entity:String}         AND feature_name IN {names:Array(String)} AND event_time <= {at:DateTime64(6, 'UTC')}         AND available_at <= {available:DateTime64(6, 'UTC')}         ORDER BY event_time DESC, available_at DESC, version DESC, event_id DESC         LIMIT 1 BY feature_name"""`. Within `get_features_as_of`.

### Line 282

```text
        WHERE tenant_id = {tenant:String} AND entity_id = {entity:String}
```

Set `sql` from `"""SELECT feature_name, value, event_time, available_at FROM feature_events FINAL         WHERE tenant_id = {tenant:String} AND entity_id = {entity:String}         AND feature_name IN {names:Array(String)} AND event_time <= {at:DateTime64(6, 'UTC')}         AND available_at <= {available:DateTime64(6, 'UTC')}         ORDER BY event_time DESC, available_at DESC, version DESC, event_id DESC         LIMIT 1 BY feature_name"""`. Within `get_features_as_of`.

### Line 283

```text
        AND feature_name IN {names:Array(String)} AND event_time <= {at:DateTime64(6, 'UTC')}
```

Set `sql` from `"""SELECT feature_name, value, event_time, available_at FROM feature_events FINAL         WHERE tenant_id = {tenant:String} AND entity_id = {entity:String}         AND feature_name IN {names:Array(String)} AND event_time <= {at:DateTime64(6, 'UTC')}         AND available_at <= {available:DateTime64(6, 'UTC')}         ORDER BY event_time DESC, available_at DESC, version DESC, event_id DESC         LIMIT 1 BY feature_name"""`. Within `get_features_as_of`.

### Line 284

```text
        AND available_at <= {available:DateTime64(6, 'UTC')}
```

Set `sql` from `"""SELECT feature_name, value, event_time, available_at FROM feature_events FINAL         WHERE tenant_id = {tenant:String} AND entity_id = {entity:String}         AND feature_name IN {names:Array(String)} AND event_time <= {at:DateTime64(6, 'UTC')}         AND available_at <= {available:DateTime64(6, 'UTC')}         ORDER BY event_time DESC, available_at DESC, version DESC, event_id DESC         LIMIT 1 BY feature_name"""`. Within `get_features_as_of`.

### Line 285

```text
        ORDER BY event_time DESC, available_at DESC, version DESC, event_id DESC
```

Set `sql` from `"""SELECT feature_name, value, event_time, available_at FROM feature_events FINAL         WHERE tenant_id = {tenant:String} AND entity_id = {entity:String}         AND feature_name IN {names:Array(String)} AND event_time <= {at:DateTime64(6, 'UTC')}         AND available_at <= {available:DateTime64(6, 'UTC')}         ORDER BY event_time DESC, available_at DESC, version DESC, event_id DESC         LIMIT 1 BY feature_name"""`. Within `get_features_as_of`.

### Line 286

```text
        LIMIT 1 BY feature_name"""
```

Set `sql` from `"""SELECT feature_name, value, event_time, available_at FROM feature_events FINAL         WHERE tenant_id = {tenant:String} AND entity_id = {entity:String}         AND feature_name IN {names:Array(String)} AND event_time <= {at:DateTime64(6, 'UTC')}         AND available_at <= {available:DateTime64(6, 'UTC')}         ORDER BY event_time DESC, available_at DESC, version DESC, event_id DESC         LIMIT 1 BY feature_name"""`. Within `get_features_as_of`.

### Line 287

```text
        rows = {
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 288

```text
            row["feature_name"]: row
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 289

```text
            for row in self.query(
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 290

```text
                sql,
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 291

```text
                {
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 292

```text
                    "tenant": self.config.tenant_id,
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 293

```text
                    "entity": entity_id,
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 294

```text
                    "names": names,
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 295

```text
                    "at": at.astimezone(UTC),
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 296

```text
                    "available": cutoff.astimezone(UTC),
```

Set `rows` from `{             row&#91;"feature_name"&#93;: row             for row in self.query(                 sql,                 {                     "tenant": self.config.tenant_id,                     "entity": entity_id,                     "names": names,                     "at": at.astimezone(UTC),                     "available": cutoff.astimezone(UTC),                 },             ).dictionaries()         }`. Within `get_features_as_of`.

### Line 297

```text
                },
```

Close the multi-line expression for the surrounding statement. Within `get_features_as_of`.

### Line 298

```text
            ).dictionaries()
```

Close the multi-line expression for the surrounding statement. Within `get_features_as_of`.

### Line 299

```text
        }
```

Close the multi-line expression for the surrounding statement. Within `get_features_as_of`.

### Line 300

```text
        results = []
```

Set `results` from `&#91;&#93;`. Within `get_features_as_of`.

### Line 301

```text
        for name in names:
```

Process each `name` from `names`. Within `get_features_as_of`.

### Line 302

```text
            row = rows.get(name)
```

Set `row` from `rows.get(name)`. Within `get_features_as_of`.

### Line 303

```text
            stale = bool(
```

Set `stale` from `bool(                 row                 and max_age_seconds is not None                 and (at - row&#91;"event_time"&#93;).total_seconds() > max_age_seconds             )`. Within `get_features_as_of`.

### Line 304

```text
                row
```

Set `stale` from `bool(                 row                 and max_age_seconds is not None                 and (at - row&#91;"event_time"&#93;).total_seconds() > max_age_seconds             )`. Within `get_features_as_of`.

### Line 305

```text
                and max_age_seconds is not None
```

Set `stale` from `bool(                 row                 and max_age_seconds is not None                 and (at - row&#91;"event_time"&#93;).total_seconds() > max_age_seconds             )`. Within `get_features_as_of`.

### Line 306

```text
                and (at - row["event_time"]).total_seconds() > max_age_seconds
```

Set `stale` from `bool(                 row                 and max_age_seconds is not None                 and (at - row&#91;"event_time"&#93;).total_seconds() > max_age_seconds             )`. Within `get_features_as_of`.

### Line 307

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `get_features_as_of`.

### Line 308

```text
            results.append(
```

Evaluate `results.append(                 FeatureValue(                     feature_name=name,                     value=row&#91;"value"&#93; if row else None,                     event_time=row&#91;"event_time"&#93; if row else None,                     available_at=row&#91;"available_at"&#93; if row else None,                     stale=stale,                 )             )` for its documented operation or side effect. Within `get_features_as_of`.

### Line 309

```text
                FeatureValue(
```

Evaluate `results.append(                 FeatureValue(                     feature_name=name,                     value=row&#91;"value"&#93; if row else None,                     event_time=row&#91;"event_time"&#93; if row else None,                     available_at=row&#91;"available_at"&#93; if row else None,                     stale=stale,                 )             )` for its documented operation or side effect. Within `get_features_as_of`.

### Line 310

```text
                    feature_name=name,
```

Evaluate `results.append(                 FeatureValue(                     feature_name=name,                     value=row&#91;"value"&#93; if row else None,                     event_time=row&#91;"event_time"&#93; if row else None,                     available_at=row&#91;"available_at"&#93; if row else None,                     stale=stale,                 )             )` for its documented operation or side effect. Within `get_features_as_of`.

### Line 311

```text
                    value=row["value"] if row else None,
```

Evaluate `results.append(                 FeatureValue(                     feature_name=name,                     value=row&#91;"value"&#93; if row else None,                     event_time=row&#91;"event_time"&#93; if row else None,                     available_at=row&#91;"available_at"&#93; if row else None,                     stale=stale,                 )             )` for its documented operation or side effect. Within `get_features_as_of`.

### Line 312

```text
                    event_time=row["event_time"] if row else None,
```

Evaluate `results.append(                 FeatureValue(                     feature_name=name,                     value=row&#91;"value"&#93; if row else None,                     event_time=row&#91;"event_time"&#93; if row else None,                     available_at=row&#91;"available_at"&#93; if row else None,                     stale=stale,                 )             )` for its documented operation or side effect. Within `get_features_as_of`.

### Line 313

```text
                    available_at=row["available_at"] if row else None,
```

Evaluate `results.append(                 FeatureValue(                     feature_name=name,                     value=row&#91;"value"&#93; if row else None,                     event_time=row&#91;"event_time"&#93; if row else None,                     available_at=row&#91;"available_at"&#93; if row else None,                     stale=stale,                 )             )` for its documented operation or side effect. Within `get_features_as_of`.

### Line 314

```text
                    stale=stale,
```

Evaluate `results.append(                 FeatureValue(                     feature_name=name,                     value=row&#91;"value"&#93; if row else None,                     event_time=row&#91;"event_time"&#93; if row else None,                     available_at=row&#91;"available_at"&#93; if row else None,                     stale=stale,                 )             )` for its documented operation or side effect. Within `get_features_as_of`.

### Line 315

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `get_features_as_of`.

### Line 316

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `get_features_as_of`.

### Line 317

```text
        return results
```

Return `results` to the caller. Within `get_features_as_of`.
