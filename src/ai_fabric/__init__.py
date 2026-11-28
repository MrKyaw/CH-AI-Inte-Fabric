"""AI Integration Fabric's stable public facade."""

from ai_fabric.client import FabricClient
from ai_fabric.concurrency import AsyncFabricClient
from ai_fabric.config import FabricConfig
from ai_fabric.errors import (
    AmbiguousWriteError,
    ClosedError,
    FabricError,
    QueryError,
    QueueFullError,
    TenantError,
)
from ai_fabric.types import (
    Document,
    FeatureEvent,
    FeatureValue,
    InsertReceipt,
    QueryResult,
    RagAnswer,
    SearchHit,
)

__all__ = [
    "AmbiguousWriteError",
    "AsyncFabricClient",
    "ClosedError",
    "Document",
    "FabricClient",
    "FabricConfig",
    "FabricError",
    "FeatureEvent",
    "FeatureValue",
    "InsertReceipt",
    "QueryError",
    "QueryResult",
    "QueueFullError",
    "RagAnswer",
    "SearchHit",
    "TenantError",
]
