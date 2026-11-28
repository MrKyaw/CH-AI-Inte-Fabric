# `src/ai_fabric/concurrency.py`

Generated; edit the source or generator, then regenerate.

Purpose: bounded execution, shutdown, and cancellation.

SHA-256: `9f410023882b345de82da174ecbb3589458c3f957c2e266364d97303a7036e0e` · 123 source lines.

[Source](../../../../src/ai_fabric/concurrency.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Bounded async facade: cancellation stops waiting, not the underlying database call."""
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
from collections.abc import Callable, Iterable, Sequence
```

Import `Callable, Iterable, Sequence` from `collections.abc`. At module initialization.

### Line 5

```text
from concurrent.futures import ThreadPoolExecutor
```

Import `ThreadPoolExecutor` from `concurrent.futures`. At module initialization.

### Line 6

```text
from functools import partial
```

Import `partial` from `functools`. At module initialization.

### Line 7

```text
from typing import Any, Self, TypeVar
```

Import `Any, Self, TypeVar` from `typing`. At module initialization.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text
from ai_fabric.client import FabricClient
```

Import `FabricClient` from `ai_fabric.client`. At module initialization.

### Line 10

```text
from ai_fabric.config import FabricConfig
```

Import `FabricConfig` from `ai_fabric.config`. At module initialization.

### Line 11

```text
from ai_fabric.errors import ClosedError, QueueFullError
```

Import `ClosedError, QueueFullError` from `ai_fabric.errors`. At module initialization.

### Line 12

```text
from ai_fabric.types import Document, InsertReceipt, QueryResult, SearchHit
```

Import `Document, InsertReceipt, QueryResult, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text
T = TypeVar("T")
```

Set `T` from `TypeVar("T")`. At module initialization.

### Line 15

```text

```

Separate logical steps without changing execution.

### Line 16

```text

```

Separate logical steps without changing execution.

### Line 17

```text
class AsyncFabricClient:
```

Define `AsyncFabricClient` with base contract `object`.

### Line 18

```text
    def __init__(self, config: FabricConfig, *, client: FabricClient | None = None) -> None:
```

Define `__init__(self, config: FabricConfig, *, client: FabricClient | None=None)` with return type `None`.

### Line 19

```text
        self.config = config
```

Set `self.config` from `config`. Within `__init__`.

### Line 20

```text
        self._client = client
```

Set `self._client` from `client`. Within `__init__`.

### Line 21

```text
        self._executor = ThreadPoolExecutor(
```

Set `self._executor` from `ThreadPoolExecutor(             max_workers=config.max_concurrency, thread_name_prefix="fabric"         )`. Within `__init__`.

### Line 22

```text
            max_workers=config.max_concurrency, thread_name_prefix="fabric"
```

Set `self._executor` from `ThreadPoolExecutor(             max_workers=config.max_concurrency, thread_name_prefix="fabric"         )`. Within `__init__`.

### Line 23

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `__init__`.

### Line 24

```text
        self._semaphore = asyncio.Semaphore(config.max_concurrency)
```

Set `self._semaphore` from `asyncio.Semaphore(config.max_concurrency)`. Within `__init__`.

### Line 25

```text
        self._pending: set[asyncio.Task[Any]] = set()
```

Declare `self._pending` as `set&#91;asyncio.Task&#91;Any&#93;&#93;` with `set()`. Within `__init__`.

### Line 26

```text
        self._closing = False
```

Set `self._closing` from `False`. Within `__init__`.

### Line 27

```text
        self._close_task: asyncio.Task[None] | None = None
```

Declare `self._close_task` as `asyncio.Task&#91;None&#93; | None` with `None`. Within `__init__`.

### Line 28

```text

```

Separate logical steps without changing execution.

### Line 29

```text
    async def __aenter__(self) -> Self:
```

Define asynchronous `__aenter__(self)` with return type `Self`.

### Line 30

```text
        if self._closing:
```

Select the branch using `self._closing`. Within `__aenter__`.

### Line 31

```text
            raise ClosedError("async client is closed")
```

Stop this path with `ClosedError("async client is closed")`; preserve the failure rather than reporting success. Within `__aenter__`.

### Line 32

```text
        if self._client is None:
```

Select the branch using `self._client is None`. Within `__aenter__`.

### Line 33

```text
            future = asyncio.get_running_loop().run_in_executor(
```

Set `future` from `asyncio.get_running_loop().run_in_executor(                 self._executor, FabricClient, self.config             )`. Within `__aenter__`.

### Line 34

```text
                self._executor, FabricClient, self.config
```

Set `future` from `asyncio.get_running_loop().run_in_executor(                 self._executor, FabricClient, self.config             )`. Within `__aenter__`.

### Line 35

```text
            )
```

Close the multi-line expression for the surrounding statement. Within `__aenter__`.

### Line 36

```text
            try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `__aenter__`.

### Line 37

```text
                self._client = await asyncio.shield(future)
```

Set `self._client` from `await asyncio.shield(future)`. Within `__aenter__`.

### Line 38

```text
            except BaseException:
```

Handle `BaseException` failures in the bounded recovery path. Within `__aenter__`.

### Line 39

```text
                self._closing = True
```

Set `self._closing` from `True`. Within `__aenter__`.

### Line 40

```text

```

Separate logical steps without changing execution.

### Line 41

```text
                async def cleanup() -> None:
```

Define asynchronous `cleanup()` with return type `None`.

### Line 42

```text
                    try:
```

Enter a protected operation with explicit exception or cleanup handling. Within `cleanup`.

### Line 43

```text
                        initialized = await asyncio.shield(future)
```

Set `initialized` from `await asyncio.shield(future)`. Within `cleanup`.

### Line 44

```text
                    except Exception:
```

Handle `Exception` failures in the bounded recovery path. Within `cleanup`.

### Line 45

```text
                        # The original constructor error is re-raised by __aenter__.
```

Record the implementation rationale or boundary: The original constructor error is re-raised by __aenter__.

### Line 46

```text
                        return
```

Return `no value` to the caller. Within `cleanup`.

### Line 47

```text
                    else:
```

Enter a protected operation with explicit exception or cleanup handling. Within `cleanup`.

### Line 48

```text
                        await asyncio.get_running_loop().run_in_executor(
```

Evaluate `await asyncio.get_running_loop().run_in_executor(                             self._executor, initialized.close                         )` for its documented operation or side effect. Within `cleanup`.

### Line 49

```text
                            self._executor, initialized.close
```

Evaluate `await asyncio.get_running_loop().run_in_executor(                             self._executor, initialized.close                         )` for its documented operation or side effect. Within `cleanup`.

### Line 50

```text
                        )
```

Close the multi-line expression for the surrounding statement. Within `cleanup`.

### Line 51

```text
                    finally:
```

Enter a protected operation with explicit exception or cleanup handling. Within `cleanup`.

### Line 52

```text
                        self._executor.shutdown(wait=True)
```

Evaluate `self._executor.shutdown(wait=True)` for its documented operation or side effect. Within `cleanup`.

### Line 53

```text

```

Separate logical steps without changing execution.

### Line 54

```text
                self._close_task = asyncio.create_task(cleanup())
```

Set `self._close_task` from `asyncio.create_task(cleanup())`. Within `__aenter__`.

### Line 55

```text
                await asyncio.shield(self._close_task)
```

Evaluate `await asyncio.shield(self._close_task)` for its documented operation or side effect. Within `__aenter__`.

### Line 56

```text
                raise
```

Stop this path with `no value`; preserve the failure rather than reporting success. Within `__aenter__`.

### Line 57

```text
        return self
```

Return `self` to the caller. Within `__aenter__`.

### Line 58

```text

```

Separate logical steps without changing execution.

### Line 59

```text
    async def __aexit__(self, *_: object) -> None:
```

Define asynchronous `__aexit__(self, *_: object)` with return type `None`.

### Line 60

```text
        await self.close()
```

Evaluate `await self.close()` for its documented operation or side effect. Within `__aexit__`.

### Line 61

```text

```

Separate logical steps without changing execution.

### Line 62

```text
    async def _run(self, function: Callable[..., T], *args: Any, **kwargs: Any) -> T:
```

Define asynchronous `_run(self, function: Callable&#91;..., T&#93;, *args: Any, **kwargs: Any)` with return type `T`.

### Line 63

```text
        if self._closing or self._client is None:
```

Select the branch using `self._closing or self._client is None`. Within `_run`.

### Line 64

```text
            raise ClosedError("async client is not open")
```

Stop this path with `ClosedError("async client is not open")`; preserve the failure rather than reporting success. Within `_run`.

### Line 65

```text
        if len(self._pending) >= self.config.max_concurrency + self.config.queue_capacity:
```

Select the branch using `len(self._pending) >= self.config.max_concurrency + self.config.queue_capacity`. Within `_run`.

### Line 66

```text
            raise QueueFullError("async admission queue is full")
```

Stop this path with `QueueFullError("async admission queue is full")`; preserve the failure rather than reporting success. Within `_run`.

### Line 67

```text

```

Separate logical steps without changing execution.

### Line 68

```text
        async def execute() -> T:
```

Define asynchronous `execute()` with return type `T`.

### Line 69

```text
            async with self._semaphore:
```

Enter resource context `self._semaphore` and run its cleanup on exit. Within `execute`.

### Line 70

```text
                return await asyncio.get_running_loop().run_in_executor(
```

Return `await asyncio.get_running_loop().run_in_executor(                     self._executor, partial(function, *args, **kwargs)                 )` to the caller. Within `execute`.

### Line 71

```text
                    self._executor, partial(function, *args, **kwargs)
```

Return `await asyncio.get_running_loop().run_in_executor(                     self._executor, partial(function, *args, **kwargs)                 )` to the caller. Within `execute`.

### Line 72

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `execute`.

### Line 73

```text

```

Separate logical steps without changing execution.

### Line 74

```text
        task = asyncio.create_task(execute())
```

Set `task` from `asyncio.create_task(execute())`. Within `_run`.

### Line 75

```text
        self._pending.add(task)
```

Evaluate `self._pending.add(task)` for its documented operation or side effect. Within `_run`.

### Line 76

```text

```

Separate logical steps without changing execution.

### Line 77

```text
        def completed(done: asyncio.Task[T]) -> None:
```

Define `completed(done: asyncio.Task&#91;T&#93;)` with return type `None`.

### Line 78

```text
            self._pending.discard(done)
```

Evaluate `self._pending.discard(done)` for its documented operation or side effect. Within `completed`.

### Line 79

```text
            # Retrieve unobserved errors after caller cancellation without logging payloads.
```

Record the implementation rationale or boundary: Retrieve unobserved errors after caller cancellation without logging payloads.

### Line 80

```text
            if not done.cancelled():
```

Select the branch using `not done.cancelled()`. Within `completed`.

### Line 81

```text
                done.exception()
```

Evaluate `done.exception()` for its documented operation or side effect. Within `completed`.

### Line 82

```text

```

Separate logical steps without changing execution.

### Line 83

```text
        task.add_done_callback(completed)
```

Evaluate `task.add_done_callback(completed)` for its documented operation or side effect. Within `_run`.

### Line 84

```text
        return await asyncio.shield(task)
```

Return `await asyncio.shield(task)` to the caller. Within `_run`.

### Line 85

```text

```

Separate logical steps without changing execution.

### Line 86

```text
    def _open_client(self) -> FabricClient:
```

Define `_open_client(self)` with return type `FabricClient`.

### Line 87

```text
        if self._client is None:
```

Select the branch using `self._client is None`. Within `_open_client`.

### Line 88

```text
            raise ClosedError("enter the async context before calling methods")
```

Stop this path with `ClosedError("enter the async context before calling methods")`; preserve the failure rather than reporting success. Within `_open_client`.

### Line 89

```text
        return self._client
```

Return `self._client` to the caller. Within `_open_client`.

### Line 90

```text

```

Separate logical steps without changing execution.

### Line 91

```text
    async def query(self, sql: str, parameters: dict[str, Any] | None = None) -> QueryResult:
```

Define asynchronous `query(self, sql: str, parameters: dict&#91;str, Any&#93; | None=None)` with return type `QueryResult`.

### Line 92

```text
        return await self._run(self._open_client().query, sql, parameters)
```

Return `await self._run(self._open_client().query, sql, parameters)` to the caller. Within `query`.

### Line 93

```text

```

Separate logical steps without changing execution.

### Line 94

```text
    async def insert_rows(
```

Define asynchronous `insert_rows(self, table: str, rows: Iterable&#91;Sequence&#91;Any&#93;&#93;, *, column_names: Sequence&#91;str&#93;)` with return type `InsertReceipt`.

### Line 95

```text
        self, table: str, rows: Iterable[Sequence[Any]], *, column_names: Sequence[str]
```

Define asynchronous `insert_rows(self, table: str, rows: Iterable&#91;Sequence&#91;Any&#93;&#93;, *, column_names: Sequence&#91;str&#93;)` with return type `InsertReceipt`.

### Line 96

```text
    ) -> InsertReceipt:
```

Close the multi-line expression for the surrounding statement. Within `insert_rows`.

### Line 97

```text
        return await self._run(
```

Return `await self._run(             self._open_client().insert_rows, table, rows, column_names=column_names         )` to the caller. Within `insert_rows`.

### Line 98

```text
            self._open_client().insert_rows, table, rows, column_names=column_names
```

Return `await self._run(             self._open_client().insert_rows, table, rows, column_names=column_names         )` to the caller. Within `insert_rows`.

### Line 99

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `insert_rows`.

### Line 100

```text

```

Separate logical steps without changing execution.

### Line 101

```text
    async def insert_documents(self, documents: list[Document]) -> InsertReceipt:
```

Define asynchronous `insert_documents(self, documents: list&#91;Document&#93;)` with return type `InsertReceipt`.

### Line 102

```text
        return await self._run(self._open_client().insert_documents, documents)
```

Return `await self._run(self._open_client().insert_documents, documents)` to the caller. Within `insert_documents`.

### Line 103

```text

```

Separate logical steps without changing execution.

### Line 104

```text
    async def search_vectors(
```

Define asynchronous `search_vectors(self, embedding: list&#91;float&#93;, *, k: int=5, metadata: dict&#91;str, str&#93; | None=None)` with return type `list&#91;SearchHit&#93;`.

### Line 105

```text
        self, embedding: list[float], *, k: int = 5, metadata: dict[str, str] | None = None
```

Define asynchronous `search_vectors(self, embedding: list&#91;float&#93;, *, k: int=5, metadata: dict&#91;str, str&#93; | None=None)` with return type `list&#91;SearchHit&#93;`.

### Line 106

```text
    ) -> list[SearchHit]:
```

Close the multi-line expression for the surrounding statement. Within `search_vectors`.

### Line 107

```text
        return await self._run(
```

Return `await self._run(             self._open_client().search_vectors, embedding, k=k, metadata=metadata         )` to the caller. Within `search_vectors`.

### Line 108

```text
            self._open_client().search_vectors, embedding, k=k, metadata=metadata
```

Return `await self._run(             self._open_client().search_vectors, embedding, k=k, metadata=metadata         )` to the caller. Within `search_vectors`.

### Line 109

```text
        )
```

Close the multi-line expression for the surrounding statement. Within `search_vectors`.

### Line 110

```text

```

Separate logical steps without changing execution.

### Line 111

```text
    async def close(self) -> None:
```

Define asynchronous `close(self)` with return type `None`.

### Line 112

```text
        self._closing = True
```

Set `self._closing` from `True`. Within `close`.

### Line 113

```text

```

Separate logical steps without changing execution.

### Line 114

```text
        async def shutdown() -> None:
```

Define asynchronous `shutdown()` with return type `None`.

### Line 115

```text
            if self._pending:
```

Select the branch using `self._pending`. Within `shutdown`.

### Line 116

```text
                await asyncio.gather(*tuple(self._pending), return_exceptions=True)
```

Evaluate `await asyncio.gather(*tuple(self._pending), return_exceptions=True)` for its documented operation or side effect. Within `shutdown`.

### Line 117

```text
            if self._client is not None:
```

Select the branch using `self._client is not None`. Within `shutdown`.

### Line 118

```text
                await asyncio.get_running_loop().run_in_executor(self._executor, self._client.close)
```

Evaluate `await asyncio.get_running_loop().run_in_executor(self._executor, self._client.close)` for its documented operation or side effect. Within `shutdown`.

### Line 119

```text
            self._executor.shutdown(wait=True)
```

Evaluate `self._executor.shutdown(wait=True)` for its documented operation or side effect. Within `shutdown`.

### Line 120

```text

```

Separate logical steps without changing execution.

### Line 121

```text
        if self._close_task is None:
```

Select the branch using `self._close_task is None`. Within `close`.

### Line 122

```text
            self._close_task = asyncio.create_task(shutdown())
```

Set `self._close_task` from `asyncio.create_task(shutdown())`. Within `close`.

### Line 123

```text
        await asyncio.shield(self._close_task)
```

Evaluate `await asyncio.shield(self._close_task)` for its documented operation or side effect. Within `close`.
