# `tests/unit/test_http_limits.py`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `d9b0f9b3990ca445cedc45fdd36a7470f8c171ae2f1b3f2dc7892710932b8342` · 85 source lines.

[Source](../../../../tests/unit/test_http_limits.py) · [Walkthrough index](../../index.md)

### Line 1

```text
"""ASGI body limits apply to actual chunks before application parsing or side effects."""
```

Document the purpose and behavior of `module`.

### Line 2

```text

```

Separate logical steps without changing execution.

### Line 3

```text
import json
```

Load dependencies: `json`. At module initialization.

### Line 4

```text
from collections import deque
```

Import `deque` from `collections`. At module initialization.

### Line 5

```text
from unittest.mock import AsyncMock
```

Import `AsyncMock` from `unittest.mock`. At module initialization.

### Line 6

```text

```

Separate logical steps without changing execution.

### Line 7

```text
import pytest
```

Load dependencies: `pytest`. At module initialization.

### Line 8

```text

```

Separate logical steps without changing execution.

### Line 9

```text
from ai_fabric.http_limits import RequestSizeLimit
```

Import `RequestSizeLimit` from `ai_fabric.http_limits`. At module initialization.

### Line 10

```text

```

Separate logical steps without changing execution.

### Line 11

```text

```

Separate logical steps without changing execution.

### Line 12

```text
@pytest.mark.parametrize("headers", [[], [(b"content-length", b"1")]])
```

Complete Python expression syntax used by the surrounding operation.

### Line 13

```text
async def test_chunked_oversize_is_rejected_before_downstream_app(
```

Define asynchronous `test_chunked_oversize_is_rejected_before_downstream_app(headers: list&#91;tuple&#91;bytes, bytes&#93;&#93;)` with return type `None`.

### Line 14

```text
    headers: list[tuple[bytes, bytes]],
```

Define asynchronous `test_chunked_oversize_is_rejected_before_downstream_app(headers: list&#91;tuple&#91;bytes, bytes&#93;&#93;)` with return type `None`.

### Line 15

```text
) -> None:
```

Close the multi-line expression for the surrounding statement. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 16

```text
    chunks = deque(
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": b"123", "more_body": True},             {"type": "http.request", "body": b"456", "more_body": True},             {"type": "http.request", "body": b"unread-tail", "more_body": False},         &#93;     )`. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 17

```text
        [
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": b"123", "more_body": True},             {"type": "http.request", "body": b"456", "more_body": True},             {"type": "http.request", "body": b"unread-tail", "more_body": False},         &#93;     )`. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 18

```text
            {"type": "http.request", "body": b"123", "more_body": True},
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": b"123", "more_body": True},             {"type": "http.request", "body": b"456", "more_body": True},             {"type": "http.request", "body": b"unread-tail", "more_body": False},         &#93;     )`. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 19

```text
            {"type": "http.request", "body": b"456", "more_body": True},
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": b"123", "more_body": True},             {"type": "http.request", "body": b"456", "more_body": True},             {"type": "http.request", "body": b"unread-tail", "more_body": False},         &#93;     )`. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 20

```text
            {"type": "http.request", "body": b"unread-tail", "more_body": False},
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": b"123", "more_body": True},             {"type": "http.request", "body": b"456", "more_body": True},             {"type": "http.request", "body": b"unread-tail", "more_body": False},         &#93;     )`. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 21

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 22

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 23

```text
    receive = AsyncMock(side_effect=lambda: chunks.popleft())
```

Set `receive` from `AsyncMock(side_effect=lambda: chunks.popleft())`. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 24

```text
    send, application = AsyncMock(), AsyncMock()
```

Set `send, application` from `AsyncMock(), AsyncMock()`. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 25

```text
    middleware = RequestSizeLimit(application, max_bytes=5)
```

Set `middleware` from `RequestSizeLimit(application, max_bytes=5)`. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 26

```text
    await middleware({"type": "http", "headers": headers}, receive, send)
```

Evaluate `await middleware({"type": "http", "headers": headers}, receive, send)` for its documented operation or side effect. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 27

```text
    application.assert_not_awaited()
```

Evaluate `application.assert_not_awaited()` for its documented operation or side effect. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 28

```text
    assert receive.await_count == 2
```

Require `receive.await_count == 2`; a false result fails this assertion. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 29

```text
    assert len(chunks) == 1
```

Require `len(chunks) == 1`; a false result fails this assertion. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 30

```text
    messages = [call.args[0] for call in send.await_args_list]
```

Set `messages` from `&#91;call.args&#91;0&#93; for call in send.await_args_list&#93;`. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 31

```text
    assert messages[0]["type"] == "http.response.start"
```

Require `messages&#91;0&#93;&#91;"type"&#93; == "http.response.start"`; a false result fails this assertion. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 32

```text
    assert messages[0]["status"] == 413
```

Require `messages&#91;0&#93;&#91;"status"&#93; == 413`; a false result fails this assertion. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 33

```text
    assert json.loads(messages[1]["body"]) == {"detail": "request body too large"}
```

Require `json.loads(messages&#91;1&#93;&#91;"body"&#93;) == {"detail": "request body too large"}`; a false result fails this assertion. Within `test_chunked_oversize_is_rejected_before_downstream_app`.

### Line 34

```text

```

Separate logical steps without changing execution.

### Line 35

```text

```

Separate logical steps without changing execution.

### Line 36

```text
@pytest.mark.parametrize("bodies", [[b""], [b"12345"], [b"12", b"", b"345"]])
```

Complete Python expression syntax used by the surrounding operation.

### Line 37

```text
async def test_small_exact_limit_and_empty_body_forward_once(bodies: list[bytes]) -> None:
```

Define asynchronous `test_small_exact_limit_and_empty_body_forward_once(bodies: list&#91;bytes&#93;)` with return type `None`.

### Line 38

```text
    chunks = deque(
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": body, "more_body": index < len(bodies) - 1}             for index, body in enumerate(bodies)         &#93;         + &#91;{"type": "http.disconnect"}&#93;     )`. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 39

```text
        [
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": body, "more_body": index < len(bodies) - 1}             for index, body in enumerate(bodies)         &#93;         + &#91;{"type": "http.disconnect"}&#93;     )`. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 40

```text
            {"type": "http.request", "body": body, "more_body": index < len(bodies) - 1}
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": body, "more_body": index < len(bodies) - 1}             for index, body in enumerate(bodies)         &#93;         + &#91;{"type": "http.disconnect"}&#93;     )`. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 41

```text
            for index, body in enumerate(bodies)
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": body, "more_body": index < len(bodies) - 1}             for index, body in enumerate(bodies)         &#93;         + &#91;{"type": "http.disconnect"}&#93;     )`. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 42

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 43

```text
        + [{"type": "http.disconnect"}]
```

Set `chunks` from `deque(         &#91;             {"type": "http.request", "body": body, "more_body": index < len(bodies) - 1}             for index, body in enumerate(bodies)         &#93;         + &#91;{"type": "http.disconnect"}&#93;     )`. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 44

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 45

```text
    receive = AsyncMock(side_effect=lambda: chunks.popleft())
```

Set `receive` from `AsyncMock(side_effect=lambda: chunks.popleft())`. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 46

```text
    scope = {"type": "http"}
```

Set `scope` from `{"type": "http"}`. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 47

```text
    send = AsyncMock()
```

Set `send` from `AsyncMock()`. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 48

```text
    observed = []
```

Set `observed` from `&#91;&#93;`. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 49

```text

```

Separate logical steps without changing execution.

### Line 50

```text
    async def downstream(app_scope: object, buffered: object, app_send: object) -> None:
```

Define asynchronous `downstream(app_scope: object, buffered: object, app_send: object)` with return type `None`.

### Line 51

```text
        assert app_scope is scope and app_send is send
```

Require `app_scope is scope and app_send is send`; a false result fails this assertion. Within `downstream`.

### Line 52

```text
        observed.append(await buffered())
```

Evaluate `observed.append(await buffered())` for its documented operation or side effect. Within `downstream`.

### Line 53

```text
        observed.append(await buffered())
```

Evaluate `observed.append(await buffered())` for its documented operation or side effect. Within `downstream`.

### Line 54

```text

```

Separate logical steps without changing execution.

### Line 55

```text
    await RequestSizeLimit(downstream, max_bytes=5)(scope, receive, send)
```

Evaluate `await RequestSizeLimit(downstream, max_bytes=5)(scope, receive, send)` for its documented operation or side effect. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 56

```text
    assert observed == [
```

Require `observed == &#91;         {"type": "http.request", "body": b"".join(bodies), "more_body": False},         {"type": "http.disconnect"},     &#93;`; a false result fails this assertion. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 57

```text
        {"type": "http.request", "body": b"".join(bodies), "more_body": False},
```

Require `observed == &#91;         {"type": "http.request", "body": b"".join(bodies), "more_body": False},         {"type": "http.disconnect"},     &#93;`; a false result fails this assertion. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 58

```text
        {"type": "http.disconnect"},
```

Require `observed == &#91;         {"type": "http.request", "body": b"".join(bodies), "more_body": False},         {"type": "http.disconnect"},     &#93;`; a false result fails this assertion. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 59

```text
    ]
```

Close the multi-line expression for the surrounding statement. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 60

```text
    assert receive.await_count == len(bodies) + 1
```

Require `receive.await_count == len(bodies) + 1`; a false result fails this assertion. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 61

```text
    send.assert_not_awaited()
```

Evaluate `send.assert_not_awaited()` for its documented operation or side effect. Within `test_small_exact_limit_and_empty_body_forward_once`.

### Line 62

```text

```

Separate logical steps without changing execution.

### Line 63

```text

```

Separate logical steps without changing execution.

### Line 64

```text
async def test_disconnect_during_body_does_not_call_application() -> None:
```

Define asynchronous `test_disconnect_during_body_does_not_call_application()` with return type `None`.

### Line 65

```text
    receive = AsyncMock(
```

Set `receive` from `AsyncMock(         side_effect=&#91;             {"type": "http.request", "body": b"12", "more_body": True},             {"type": "http.disconnect"},         &#93;     )`. Within `test_disconnect_during_body_does_not_call_application`.

### Line 66

```text
        side_effect=[
```

Set `receive` from `AsyncMock(         side_effect=&#91;             {"type": "http.request", "body": b"12", "more_body": True},             {"type": "http.disconnect"},         &#93;     )`. Within `test_disconnect_during_body_does_not_call_application`.

### Line 67

```text
            {"type": "http.request", "body": b"12", "more_body": True},
```

Set `receive` from `AsyncMock(         side_effect=&#91;             {"type": "http.request", "body": b"12", "more_body": True},             {"type": "http.disconnect"},         &#93;     )`. Within `test_disconnect_during_body_does_not_call_application`.

### Line 68

```text
            {"type": "http.disconnect"},
```

Set `receive` from `AsyncMock(         side_effect=&#91;             {"type": "http.request", "body": b"12", "more_body": True},             {"type": "http.disconnect"},         &#93;     )`. Within `test_disconnect_during_body_does_not_call_application`.

### Line 69

```text
        ]
```

Close the multi-line expression for the surrounding statement. Within `test_disconnect_during_body_does_not_call_application`.

### Line 70

```text
    )
```

Close the multi-line expression for the surrounding statement. Within `test_disconnect_during_body_does_not_call_application`.

### Line 71

```text
    send, application = AsyncMock(), AsyncMock()
```

Set `send, application` from `AsyncMock(), AsyncMock()`. Within `test_disconnect_during_body_does_not_call_application`.

### Line 72

```text
    await RequestSizeLimit(application, max_bytes=5)({"type": "http"}, receive, send)
```

Evaluate `await RequestSizeLimit(application, max_bytes=5)({"type": "http"}, receive, send)` for its documented operation or side effect. Within `test_disconnect_during_body_does_not_call_application`.

### Line 73

```text
    assert receive.await_count == 2
```

Require `receive.await_count == 2`; a false result fails this assertion. Within `test_disconnect_during_body_does_not_call_application`.

### Line 74

```text
    application.assert_not_awaited()
```

Evaluate `application.assert_not_awaited()` for its documented operation or side effect. Within `test_disconnect_during_body_does_not_call_application`.

### Line 75

```text
    send.assert_not_awaited()
```

Evaluate `send.assert_not_awaited()` for its documented operation or side effect. Within `test_disconnect_during_body_does_not_call_application`.

### Line 76

```text

```

Separate logical steps without changing execution.

### Line 77

```text

```

Separate logical steps without changing execution.

### Line 78

```text
@pytest.mark.parametrize("kind", ["websocket", "lifespan"])
```

Complete Python expression syntax used by the surrounding operation.

### Line 79

```text
async def test_non_http_scope_is_passed_through_unchanged(kind: str) -> None:
```

Define asynchronous `test_non_http_scope_is_passed_through_unchanged(kind: str)` with return type `None`.

### Line 80

```text
    scope = {"type": kind}
```

Set `scope` from `{"type": kind}`. Within `test_non_http_scope_is_passed_through_unchanged`.

### Line 81

```text
    receive, send, application = AsyncMock(), AsyncMock(), AsyncMock()
```

Set `receive, send, application` from `AsyncMock(), AsyncMock(), AsyncMock()`. Within `test_non_http_scope_is_passed_through_unchanged`.

### Line 82

```text
    await RequestSizeLimit(application, max_bytes=5)(scope, receive, send)
```

Evaluate `await RequestSizeLimit(application, max_bytes=5)(scope, receive, send)` for its documented operation or side effect. Within `test_non_http_scope_is_passed_through_unchanged`.

### Line 83

```text
    application.assert_awaited_once_with(scope, receive, send)
```

Evaluate `application.assert_awaited_once_with(scope, receive, send)` for its documented operation or side effect. Within `test_non_http_scope_is_passed_through_unchanged`.

### Line 84

```text
    receive.assert_not_awaited()
```

Evaluate `receive.assert_not_awaited()` for its documented operation or side effect. Within `test_non_http_scope_is_passed_through_unchanged`.

### Line 85

```text
    send.assert_not_awaited()
```

Evaluate `send.assert_not_awaited()` for its documented operation or side effect. Within `test_non_http_scope_is_passed_through_unchanged`.
