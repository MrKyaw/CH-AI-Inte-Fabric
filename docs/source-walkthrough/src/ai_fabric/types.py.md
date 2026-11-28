# `src/ai_fabric/types.py`

Generated; edit the source or generator, then regenerate.

Purpose: public data contracts.

SHA-256: `7bcf8c34fad75fc0a6b555506f17ce0f304f8b94bc89da717a17b52181c5fd75` · 90 source lines.

[Source](../../../../src/ai_fabric/types.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Validated public records; tenant and model identity travel with every document."""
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
from datetime import UTC, datetime
```

Import `UTC, datetime` from `datetime`. At module initialization.

### Line 5

```text
from typing import Any
```

Import `Any` from `typing`. At module initialization.

### Line 6

```text
from uuid import uuid4
```

Import `uuid4` from `uuid`. At module initialization.

### Line 7

```text

```

Separate logical steps without changing execution.

### Line 8

```text
from pydantic import BaseModel, ConfigDict, Field, field_validator
```

Import `BaseModel, ConfigDict, Field, field_validator` from `pydantic`. At module initialization.

### Line 9

```text

```

Separate logical steps without changing execution.

### Line 10

```text

```

Separate logical steps without changing execution.

### Line 11

```text
class Record(BaseModel):
```

Define `Record` with base contract `BaseModel`.

### Line 12

```text
    model_config = ConfigDict(extra="forbid", frozen=True)
```

Set `model_config` from `ConfigDict(extra='forbid', frozen=True)`. Within `Record`.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text

```

Separate logical steps without changing execution.

### Line 15

```text
class QueryResult(Record):
```

Define `QueryResult` with base contract `Record`.

### Line 16

```text
    columns: tuple[str, ...]
```

Declare `columns` as `tuple&#91;str, ...&#93;` with `no value`. Within `QueryResult`.

### Line 17

```text
    rows: tuple[tuple[Any, ...], ...]
```

Declare `rows` as `tuple&#91;tuple&#91;Any, ...&#93;, ...&#93;` with `no value`. Within `QueryResult`.

### Line 18

```text
    query_id: str
```

Declare `query_id` as `str` with `no value`. Within `QueryResult`.

### Line 19

```text

```

Separate logical steps without changing execution.

### Line 20

```text
    def dictionaries(self) -> list[dict[str, Any]]:
```

Define `dictionaries(self)` with return type `list&#91;dict&#91;str, Any&#93;&#93;`.

### Line 21

```text
        return [dict(zip(self.columns, row, strict=True)) for row in self.rows]
```

Return `&#91;dict(zip(self.columns, row, strict=True)) for row in self.rows&#93;` to the caller. Within `dictionaries`.

### Line 22

```text

```

Separate logical steps without changing execution.

### Line 23

```text

```

Separate logical steps without changing execution.

### Line 24

```text
class InsertReceipt(Record):
```

Define `InsertReceipt` with base contract `Record`.

### Line 25

```text
    rows: int
```

Declare `rows` as `int` with `no value`. Within `InsertReceipt`.

### Line 26

```text
    batches: int
```

Declare `batches` as `int` with `no value`. Within `InsertReceipt`.

### Line 27

```text
    query_ids: tuple[str, ...]
```

Declare `query_ids` as `tuple&#91;str, ...&#93;` with `no value`. Within `InsertReceipt`.

### Line 28

```text

```

Separate logical steps without changing execution.

### Line 29

```text

```

Separate logical steps without changing execution.

### Line 30

```text
class Document(Record):
```

Define `Document` with base contract `Record`.

### Line 31

```text
    tenant_id: str = Field(min_length=1, max_length=128)
```

Declare `tenant_id` as `str` with `Field(min_length=1, max_length=128)`. Within `Document`.

### Line 32

```text
    document_id: str = Field(min_length=1, max_length=256)
```

Declare `document_id` as `str` with `Field(min_length=1, max_length=256)`. Within `Document`.

### Line 33

```text
    chunk_id: str = "0"
```

Declare `chunk_id` as `str` with `'0'`. Within `Document`.

### Line 34

```text
    text: str = Field(min_length=1, max_length=100_000)
```

Declare `text` as `str` with `Field(min_length=1, max_length=100000)`. Within `Document`.

### Line 35

```text
    embedding: list[float] = Field(min_length=1, max_length=4096)
```

Declare `embedding` as `list&#91;float&#93;` with `Field(min_length=1, max_length=4096)`. Within `Document`.

### Line 36

```text
    model_version: str = Field(min_length=1, max_length=256)
```

Declare `model_version` as `str` with `Field(min_length=1, max_length=256)`. Within `Document`.

### Line 37

```text
    metadata: dict[str, str] = Field(default_factory=dict)
```

Declare `metadata` as `dict&#91;str, str&#93;` with `Field(default_factory=dict)`. Within `Document`.

### Line 38

```text
    version: int = Field(default=1, ge=1)
```

Declare `version` as `int` with `Field(default=1, ge=1)`. Within `Document`.

### Line 39

```text
    ingested_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
```

Declare `ingested_at` as `datetime` with `Field(default_factory=lambda: datetime.now(UTC))`. Within `Document`.

### Line 40

```text

```

Separate logical steps without changing execution.

### Line 41

```text
    @field_validator("embedding")
```

Apply a decorator to register or transform the following definition: `field_validator("embedding")`.

### Line 42

```text
    @classmethod
```

Apply a decorator to register or transform the following definition: `classmethod`.

### Line 43

```text
    def valid_vector(cls, value: list[float]) -> list[float]:
```

Define `valid_vector(cls, value: list&#91;float&#93;)` with return type `list&#91;float&#93;`.

### Line 44

```text
        if not all(math.isfinite(x) for x in value) or not any(value):
```

Select the branch using `not all((math.isfinite(x) for x in value)) or not any(value)`. Within `valid_vector`.

### Line 45

```text
            raise ValueError("embedding must be finite and nonzero")
```

Stop this path with `ValueError('embedding must be finite and nonzero')`; preserve the failure rather than reporting success. Within `valid_vector`.

### Line 46

```text
        return value
```

Return `value` to the caller. Within `valid_vector`.

### Line 47

```text

```

Separate logical steps without changing execution.

### Line 48

```text
    @field_validator("ingested_at")
```

Apply a decorator to register or transform the following definition: `field_validator("ingested_at")`.

### Line 49

```text
    @classmethod
```

Apply a decorator to register or transform the following definition: `classmethod`.

### Line 50

```text
    def aware(cls, value: datetime) -> datetime:
```

Define `aware(cls, value: datetime)` with return type `datetime`.

### Line 51

```text
        if value.tzinfo is None:
```

Select the branch using `value.tzinfo is None`. Within `aware`.

### Line 52

```text
            raise ValueError("timestamp requires timezone")
```

Stop this path with `ValueError('timestamp requires timezone')`; preserve the failure rather than reporting success. Within `aware`.

### Line 53

```text
        return value.astimezone(UTC)
```

Return `value.astimezone(UTC)` to the caller. Within `aware`.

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
class SearchHit(Record):
```

Define `SearchHit` with base contract `Record`.

### Line 57

```text
    document: Document
```

Declare `document` as `Document` with `no value`. Within `SearchHit`.

### Line 58

```text
    score: float
```

Declare `score` as `float` with `no value`. Within `SearchHit`.

### Line 59

```text

```

Separate logical steps without changing execution.

### Line 60

```text

```

Separate logical steps without changing execution.

### Line 61

```text
class FeatureEvent(Record):
```

Define `FeatureEvent` with base contract `Record`.

### Line 62

```text
    tenant_id: str = Field(min_length=1, max_length=128)
```

Declare `tenant_id` as `str` with `Field(min_length=1, max_length=128)`. Within `FeatureEvent`.

### Line 63

```text
    entity_id: str = Field(min_length=1)
```

Declare `entity_id` as `str` with `Field(min_length=1)`. Within `FeatureEvent`.

### Line 64

```text
    feature_name: str = Field(min_length=1)
```

Declare `feature_name` as `str` with `Field(min_length=1)`. Within `FeatureEvent`.

### Line 65

```text
    event_time: datetime
```

Declare `event_time` as `datetime` with `no value`. Within `FeatureEvent`.

### Line 66

```text
    available_at: datetime
```

Declare `available_at` as `datetime` with `no value`. Within `FeatureEvent`.

### Line 67

```text
    value: float = Field(allow_inf_nan=False)
```

Declare `value` as `float` with `Field(allow_inf_nan=False)`. Within `FeatureEvent`.

### Line 68

```text
    version: int = Field(default=1, ge=1)
```

Declare `version` as `int` with `Field(default=1, ge=1)`. Within `FeatureEvent`.

### Line 69

```text
    event_id: str = Field(default_factory=lambda: str(uuid4()))
```

Declare `event_id` as `str` with `Field(default_factory=lambda: str(uuid4()))`. Within `FeatureEvent`.

### Line 70

```text

```

Separate logical steps without changing execution.

### Line 71

```text
    @field_validator("event_time", "available_at")
```

Apply a decorator to register or transform the following definition: `field_validator("event_time", "available_at")`.

### Line 72

```text
    @classmethod
```

Apply a decorator to register or transform the following definition: `classmethod`.

### Line 73

```text
    def aware(cls, value: datetime) -> datetime:
```

Define `aware(cls, value: datetime)` with return type `datetime`.

### Line 74

```text
        if value.tzinfo is None:
```

Select the branch using `value.tzinfo is None`. Within `aware`.

### Line 75

```text
            raise ValueError("timestamp requires timezone")
```

Stop this path with `ValueError('timestamp requires timezone')`; preserve the failure rather than reporting success. Within `aware`.

### Line 76

```text
        return value.astimezone(UTC)
```

Return `value.astimezone(UTC)` to the caller. Within `aware`.

### Line 77

```text

```

Separate logical steps without changing execution.

### Line 78

```text

```

Separate logical steps without changing execution.

### Line 79

```text
class FeatureValue(Record):
```

Define `FeatureValue` with base contract `Record`.

### Line 80

```text
    feature_name: str
```

Declare `feature_name` as `str` with `no value`. Within `FeatureValue`.

### Line 81

```text
    value: float | None
```

Declare `value` as `float | None` with `no value`. Within `FeatureValue`.

### Line 82

```text
    event_time: datetime | None
```

Declare `event_time` as `datetime | None` with `no value`. Within `FeatureValue`.

### Line 83

```text
    available_at: datetime | None
```

Declare `available_at` as `datetime | None` with `no value`. Within `FeatureValue`.

### Line 84

```text
    stale: bool
```

Declare `stale` as `bool` with `no value`. Within `FeatureValue`.

### Line 85

```text

```

Separate logical steps without changing execution.

### Line 86

```text

```

Separate logical steps without changing execution.

### Line 87

```text
class RagAnswer(Record):
```

Define `RagAnswer` with base contract `Record`.

### Line 88

```text
    answer: str
```

Declare `answer` as `str` with `no value`. Within `RagAnswer`.

### Line 89

```text
    sources: list[SearchHit]
```

Declare `sources` as `list&#91;SearchHit&#93;` with `no value`. Within `RagAnswer`.

### Line 90

```text
    mode: str = "extracts"
```

Declare `mode` as `str` with `'extracts'`. Within `RagAnswer`.
