# `src/ai_fabric/http_limits.py`

Generated; edit the source or generator, then regenerate.

Purpose: the request-byte boundary before JSON parsing.

SHA-256: `05ce4d41488c780dcdd83cb3d83cc149e1665a24fffab1942d02b3eec8e3f75f` · 38 source lines.

[Source](../../../../src/ai_fabric/http_limits.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""Bound HTTP request bodies before JSON parsing, including chunked requests."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
from starlette.responses import JSONResponse
```

Import `JSONResponse` from `starlette.responses`. At module initialization.

### Line 4

```text
from starlette.types import ASGIApp, Message, Receive, Scope, Send
```

Import `ASGIApp, Message, Receive, Scope, Send` from `starlette.types`. At module initialization.

### Line 5

```text

```

Separate logical steps without changing execution.

### Line 6

```text

```

Separate logical steps without changing execution.

### Line 7

```text
class RequestSizeLimit:
```

Define `RequestSizeLimit` with base contract `object`.

### Line 8

```text
    def __init__(self, app: ASGIApp, max_bytes: int = 4 * 1024 * 1024) -> None:
```

Define `__init__(self, app: ASGIApp, max_bytes: int=4 * 1024 * 1024)` with return type `None`.

### Line 9

```text
        self.app = app
```

Set `self.app` from `app`. Within `__init__`.

### Line 10

```text
        self.max_bytes = max_bytes
```

Set `self.max_bytes` from `max_bytes`. Within `__init__`.

### Line 11

```text

```

Separate logical steps without changing execution.

### Line 12

```text
    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
```

Define asynchronous `__call__(self, scope: Scope, receive: Receive, send: Send)` with return type `None`.

### Line 13

```text
        if scope["type"] != "http":
```

Select the branch using `scope&#91;"type"&#93; != "http"`. Within `__call__`.

### Line 14

```text
            await self.app(scope, receive, send)
```

Evaluate `await self.app(scope, receive, send)` for its documented operation or side effect. Within `__call__`.

### Line 15

```text
            return
```

Return `no value` to the caller. Within `__call__`.

### Line 16

```text
        content = bytearray()
```

Set `content` from `bytearray()`. Within `__call__`.

### Line 17

```text
        while True:
```

Continue only while `True` remains true. Within `__call__`.

### Line 18

```text
            message = await receive()
```

Set `message` from `await receive()`. Within `__call__`.

### Line 19

```text
            if message["type"] == "http.disconnect":
```

Select the branch using `message&#91;"type"&#93; == "http.disconnect"`. Within `__call__`.

### Line 20

```text
                return
```

Return `no value` to the caller. Within `__call__`.

### Line 21

```text
            content.extend(message.get("body", b""))
```

Evaluate `content.extend(message.get("body", b""))` for its documented operation or side effect. Within `__call__`.

### Line 22

```text
            if len(content) > self.max_bytes:
```

Select the branch using `len(content) > self.max_bytes`. Within `__call__`.

### Line 23

```text
                await JSONResponse(status_code=413, content={"detail": "request body too large"})(
```

Evaluate `await JSONResponse(status_code=413, content={"detail": "request body too large"})(                     scope, receive, send                 )` for its documented operation or side effect. Within `__call__`.

### Line 24

```text
                    scope, receive, send
```

Evaluate `await JSONResponse(status_code=413, content={"detail": "request body too large"})(                     scope, receive, send                 )` for its documented operation or side effect. Within `__call__`.

### Line 25

```text
                )
```

Close the multi-line expression for the surrounding statement. Within `__call__`.

### Line 26

```text
                return
```

Return `no value` to the caller. Within `__call__`.

### Line 27

```text
            if not message.get("more_body", False):
```

Select the branch using `not message.get("more_body", False)`. Within `__call__`.

### Line 28

```text
                break
```

Stop this loop when its completion or bound has been reached. Within `__call__`.

### Line 29

```text
        delivered = False
```

Set `delivered` from `False`. Within `__call__`.

### Line 30

```text

```

Separate logical steps without changing execution.

### Line 31

```text
        async def buffered_receive() -> Message:
```

Define asynchronous `buffered_receive()` with return type `Message`.

### Line 32

```text
            nonlocal delivered
```

Complete `Nonlocal` syntax in the surrounding operation. Within `buffered_receive`.

### Line 33

```text
            if not delivered:
```

Select the branch using `not delivered`. Within `buffered_receive`.

### Line 34

```text
                delivered = True
```

Set `delivered` from `True`. Within `buffered_receive`.

### Line 35

```text
                return {"type": "http.request", "body": bytes(content), "more_body": False}
```

Return `{"type": "http.request", "body": bytes(content), "more_body": False}` to the caller. Within `buffered_receive`.

### Line 36

```text
            return await receive()
```

Return `await receive()` to the caller. Within `buffered_receive`.

### Line 37

```text

```

Separate logical steps without changing execution.

### Line 38

```text
        await self.app(scope, buffered_receive, send)
```

Evaluate `await self.app(scope, buffered_receive, send)` for its documented operation or side effect. Within `__call__`.
