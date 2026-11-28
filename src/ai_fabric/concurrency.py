"""Bounded async facade: cancellation stops waiting, not the underlying database call."""

import asyncio
from collections.abc import Callable, Iterable, Sequence
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from typing import Any, Self, TypeVar

from ai_fabric.client import FabricClient
from ai_fabric.config import FabricConfig
from ai_fabric.errors import ClosedError, QueueFullError
from ai_fabric.types import Document, InsertReceipt, QueryResult, SearchHit

T = TypeVar("T")


class AsyncFabricClient:
    def __init__(self, config: FabricConfig, *, client: FabricClient | None = None) -> None:
        self.config = config
        self._client = client
        self._executor = ThreadPoolExecutor(
            max_workers=config.max_concurrency, thread_name_prefix="fabric"
        )
        self._semaphore = asyncio.Semaphore(config.max_concurrency)
        self._pending: set[asyncio.Task[Any]] = set()
        self._closing = False
        self._close_task: asyncio.Task[None] | None = None

    async def __aenter__(self) -> Self:
        if self._closing:
            raise ClosedError("async client is closed")
        if self._client is None:
            future = asyncio.get_running_loop().run_in_executor(
                self._executor, FabricClient, self.config
            )
            try:
                self._client = await asyncio.shield(future)
            except BaseException:
                self._closing = True

                async def cleanup() -> None:
                    try:
                        initialized = await asyncio.shield(future)
                    except Exception:
                        # The original constructor error is re-raised by __aenter__.
                        return
                    else:
                        await asyncio.get_running_loop().run_in_executor(
                            self._executor, initialized.close
                        )
                    finally:
                        self._executor.shutdown(wait=True)

                self._close_task = asyncio.create_task(cleanup())
                await asyncio.shield(self._close_task)
                raise
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.close()

    async def _run(self, function: Callable[..., T], *args: Any, **kwargs: Any) -> T:
        if self._closing or self._client is None:
            raise ClosedError("async client is not open")
        if len(self._pending) >= self.config.max_concurrency + self.config.queue_capacity:
            raise QueueFullError("async admission queue is full")

        async def execute() -> T:
            async with self._semaphore:
                return await asyncio.get_running_loop().run_in_executor(
                    self._executor, partial(function, *args, **kwargs)
                )

        task = asyncio.create_task(execute())
        self._pending.add(task)

        def completed(done: asyncio.Task[T]) -> None:
            self._pending.discard(done)
            # Retrieve unobserved errors after caller cancellation without logging payloads.
            if not done.cancelled():
                done.exception()

        task.add_done_callback(completed)
        return await asyncio.shield(task)

    def _open_client(self) -> FabricClient:
        if self._client is None:
            raise ClosedError("enter the async context before calling methods")
        return self._client

    async def query(self, sql: str, parameters: dict[str, Any] | None = None) -> QueryResult:
        return await self._run(self._open_client().query, sql, parameters)

    async def insert_rows(
        self, table: str, rows: Iterable[Sequence[Any]], *, column_names: Sequence[str]
    ) -> InsertReceipt:
        return await self._run(
            self._open_client().insert_rows, table, rows, column_names=column_names
        )

    async def insert_documents(self, documents: list[Document]) -> InsertReceipt:
        return await self._run(self._open_client().insert_documents, documents)

    async def search_vectors(
        self, embedding: list[float], *, k: int = 5, metadata: dict[str, str] | None = None
    ) -> list[SearchHit]:
        return await self._run(
            self._open_client().search_vectors, embedding, k=k, metadata=metadata
        )

    async def close(self) -> None:
        self._closing = True

        async def shutdown() -> None:
            if self._pending:
                await asyncio.gather(*tuple(self._pending), return_exceptions=True)
            if self._client is not None:
                await asyncio.get_running_loop().run_in_executor(self._executor, self._client.close)
            self._executor.shutdown(wait=True)

        if self._close_task is None:
            self._close_task = asyncio.create_task(shutdown())
        await asyncio.shield(self._close_task)
