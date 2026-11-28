"""Safe boundary errors deliberately omit upstream messages and query contents."""


class FabricError(RuntimeError):
    def __init__(self, message: str, *, query_id: str | None = None) -> None:
        super().__init__(message)
        self.query_id = query_id


class QueryError(FabricError):
    """A read failed or exceeded its retry budget."""


class AmbiguousWriteError(FabricError):
    """A write was attempted, but its final durable outcome is unknown."""


class ClosedError(FabricError):
    """The owning client has already shut down."""


class QueueFullError(FabricError):
    """The bounded async admission queue has no capacity."""


class TenantError(FabricError):
    """The supplied tenant does not match the authenticated scope."""
