"""Validated public records; tenant and model identity travel with every document."""

import math
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Record(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class QueryResult(Record):
    columns: tuple[str, ...]
    rows: tuple[tuple[Any, ...], ...]
    query_id: str

    def dictionaries(self) -> list[dict[str, Any]]:
        return [dict(zip(self.columns, row, strict=True)) for row in self.rows]


class InsertReceipt(Record):
    rows: int
    batches: int
    query_ids: tuple[str, ...]


class Document(Record):
    tenant_id: str = Field(min_length=1, max_length=128)
    document_id: str = Field(min_length=1, max_length=256)
    chunk_id: str = "0"
    text: str = Field(min_length=1, max_length=100_000)
    embedding: list[float] = Field(min_length=1, max_length=4096)
    model_version: str = Field(min_length=1, max_length=256)
    metadata: dict[str, str] = Field(default_factory=dict)
    version: int = Field(default=1, ge=1)
    ingested_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    @field_validator("embedding")
    @classmethod
    def valid_vector(cls, value: list[float]) -> list[float]:
        if not all(math.isfinite(x) for x in value) or not any(value):
            raise ValueError("embedding must be finite and nonzero")
        return value

    @field_validator("ingested_at")
    @classmethod
    def aware(cls, value: datetime) -> datetime:
        if value.tzinfo is None:
            raise ValueError("timestamp requires timezone")
        return value.astimezone(UTC)


class SearchHit(Record):
    document: Document
    score: float


class FeatureEvent(Record):
    tenant_id: str = Field(min_length=1, max_length=128)
    entity_id: str = Field(min_length=1)
    feature_name: str = Field(min_length=1)
    event_time: datetime
    available_at: datetime
    value: float = Field(allow_inf_nan=False)
    version: int = Field(default=1, ge=1)
    event_id: str = Field(default_factory=lambda: str(uuid4()))

    @field_validator("event_time", "available_at")
    @classmethod
    def aware(cls, value: datetime) -> datetime:
        if value.tzinfo is None:
            raise ValueError("timestamp requires timezone")
        return value.astimezone(UTC)


class FeatureValue(Record):
    feature_name: str
    value: float | None
    event_time: datetime | None
    available_at: datetime | None
    stale: bool


class RagAnswer(Record):
    answer: str
    sources: list[SearchHit]
    mode: str = "extracts"
