# `src/ai_fabric/__init__.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `0d10150159689473ae7f45b91cff1c76a1e33a54956b20baf97ffe6c67271cda` · 41 source lines.

[Source](../../../../src/ai_fabric/__init__.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""AI Integration Fabric's stable public facade."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from ai_fabric.client import FabricClient
```

Import `FabricClient` from `ai_fabric.client`. At module initialization.

### Line 4

```text
from ai_fabric.concurrency import AsyncFabricClient
```

Import `AsyncFabricClient` from `ai_fabric.concurrency`. At module initialization.

### Line 5

```text
from ai_fabric.config import FabricConfig
```

Import `FabricConfig` from `ai_fabric.config`. At module initialization.

### Line 6

```text
from ai_fabric.errors import (
```

Import `AmbiguousWriteError, ClosedError, FabricError, QueryError, QueueFullError, TenantError` from `ai_fabric.errors`. At module initialization.

### Line 7

```text
    AmbiguousWriteError,
```

Import `AmbiguousWriteError, ClosedError, FabricError, QueryError, QueueFullError, TenantError` from `ai_fabric.errors`. At module initialization.

### Line 8

```text
    ClosedError,
```

Import `AmbiguousWriteError, ClosedError, FabricError, QueryError, QueueFullError, TenantError` from `ai_fabric.errors`. At module initialization.

### Line 9

```text
    FabricError,
```

Import `AmbiguousWriteError, ClosedError, FabricError, QueryError, QueueFullError, TenantError` from `ai_fabric.errors`. At module initialization.

### Line 10

```text
    QueryError,
```

Import `AmbiguousWriteError, ClosedError, FabricError, QueryError, QueueFullError, TenantError` from `ai_fabric.errors`. At module initialization.

### Line 11

```text
    QueueFullError,
```

Import `AmbiguousWriteError, ClosedError, FabricError, QueryError, QueueFullError, TenantError` from `ai_fabric.errors`. At module initialization.

### Line 12

```text
    TenantError,
```

Import `AmbiguousWriteError, ClosedError, FabricError, QueryError, QueueFullError, TenantError` from `ai_fabric.errors`. At module initialization.

### Line 13

```text
)
```

Close the multi-line expression for the surrounding statement. At module initialization.

### Line 14

```text
from ai_fabric.types import (
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, RagAnswer, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 15

```text
    Document,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, RagAnswer, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 16

```text
    FeatureEvent,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, RagAnswer, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 17

```text
    FeatureValue,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, RagAnswer, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 18

```text
    InsertReceipt,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, RagAnswer, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 19

```text
    QueryResult,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, RagAnswer, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 20

```text
    RagAnswer,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, RagAnswer, SearchHit` from `ai_fabric.types`. At module initialization.

### Line 21

```text
    SearchHit,
```

Import `Document, FeatureEvent, FeatureValue, InsertReceipt, QueryResult, RagAnswer, SearchHit` from `ai_fabric.types`. At module initialization.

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
__all__ = [
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 25

```text
    "AmbiguousWriteError",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 26

```text
    "AsyncFabricClient",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 27

```text
    "ClosedError",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 28

```text
    "Document",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 29

```text
    "FabricClient",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 30

```text
    "FabricConfig",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 31

```text
    "FabricError",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 32

```text
    "FeatureEvent",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 33

```text
    "FeatureValue",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 34

```text
    "InsertReceipt",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 35

```text
    "QueryError",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 36

```text
    "QueryResult",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 37

```text
    "QueueFullError",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 38

```text
    "RagAnswer",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 39

```text
    "SearchHit",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 40

```text
    "TenantError",
```

Set `__all__` from `&#91;     "AmbiguousWriteError",     "AsyncFabricClient",     "ClosedError",     "Document",     "FabricClient",     "FabricConfig",     "FabricError",     "FeatureEvent",     "FeatureValue",     "InsertReceipt",     "QueryError",     "QueryResult",     "QueueFullError",     "RagAnswer",     "SearchHit",     "TenantError", &#93;`. At module initialization.

### Line 41

```text
]
```

Close the multi-line expression for the surrounding statement. At module initialization.
