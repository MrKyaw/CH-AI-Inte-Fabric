# `src/ai_fabric/errors.py`

Generated; edit the source or generator, then regenerate.

Purpose: structured failure classification.

SHA-256: `d7cbaccf28a5a61767083f0fcfd11c915dae3716faa05f39b464521645859286` · 27 source lines.

[Source](../../../../src/ai_fabric/errors.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Safe boundary errors deliberately omit upstream messages and query contents."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text

```

Separate logical steps without changing execution.

### Line 4

```text
class FabricError(RuntimeError):
```

Define `FabricError` with base contract `RuntimeError`.

### Line 5

```text
    def __init__(self, message: str, *, query_id: str | None = None) -> None:
```

Define `__init__(self, message: str, *, query_id: str | None=None)` with return type `None`.

### Line 6

```text
        super().__init__(message)
```

Evaluate `super().__init__(message)` for its documented operation or side effect. Within `__init__`.

### Line 7

```text
        self.query_id = query_id
```

Set `self.query_id` from `query_id`. Within `__init__`.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text

```

Separate logical steps without changing execution.

### Line 10

```text
class QueryError(FabricError):
```

Define `QueryError` with base contract `FabricError`.

### Line 11

```text
    """A read failed or exceeded its retry budget."""
```

Document the purpose and behavior of `QueryError`.

### Line 12

```text

```

Separate logical steps without changing execution.

### Line 13

```text

```

Separate logical steps without changing execution.

### Line 14

```text
class AmbiguousWriteError(FabricError):
```

Define `AmbiguousWriteError` with base contract `FabricError`.

### Line 15

```text
    """A write was attempted, but its final durable outcome is unknown."""
```

Document the purpose and behavior of `AmbiguousWriteError`.

### Line 16

```text

```

Separate logical steps without changing execution.

### Line 17

```text

```

Separate logical steps without changing execution.

### Line 18

```text
class ClosedError(FabricError):
```

Define `ClosedError` with base contract `FabricError`.

### Line 19

```text
    """The owning client has already shut down."""
```

Document the purpose and behavior of `ClosedError`.

### Line 20

```text

```

Separate logical steps without changing execution.

### Line 21

```text

```

Separate logical steps without changing execution.

### Line 22

```text
class QueueFullError(FabricError):
```

Define `QueueFullError` with base contract `FabricError`.

### Line 23

```text
    """The bounded async admission queue has no capacity."""
```

Document the purpose and behavior of `QueueFullError`.

### Line 24

```text

```

Separate logical steps without changing execution.

### Line 25

```text

```

Separate logical steps without changing execution.

### Line 26

```text
class TenantError(FabricError):
```

Define `TenantError` with base contract `FabricError`.

### Line 27

```text
    """The supplied tenant does not match the authenticated scope."""
```

Document the purpose and behavior of `TenantError`.
