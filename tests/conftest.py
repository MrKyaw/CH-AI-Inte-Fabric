"""Opt-in real database fixtures with a unique, isolated schema for every test."""

import os
from collections.abc import Iterator
from uuid import uuid4

import pytest

from ai_fabric import FabricClient, FabricConfig
from ai_fabric.schema import statements


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    if os.environ.get("FABRIC_INTEGRATION") != "1":
        for item in items:
            if "integration" in item.keywords:
                item.add_marker(
                    pytest.mark.skip(reason="set FABRIC_INTEGRATION=1 for real database")
                )


@pytest.fixture
def client() -> Iterator[FabricClient]:
    if os.environ.get("FABRIC_INTEGRATION") != "1":
        pytest.skip("set FABRIC_INTEGRATION=1 for real database")
    base = FabricConfig.from_env().model_copy(
        update={"database": "default", "dimensions": 3, "model_version": "test", "batch_size": 2}
    )
    database = "test_" + uuid4().hex
    with FabricClient(base) as admin:
        for sql in statements(database):
            admin.command(sql)
        try:
            with FabricClient(base.model_copy(update={"database": database})) as scoped:
                yield scoped
        finally:
            admin.command(f"DROP DATABASE {database} SYNC")


@pytest.fixture
def config(client: FabricClient) -> FabricConfig:
    return client.config
