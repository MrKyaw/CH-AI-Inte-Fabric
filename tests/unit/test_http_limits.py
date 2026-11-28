"""ASGI body limits apply to actual chunks before application parsing or side effects."""

import json
from collections import deque
from unittest.mock import AsyncMock

import pytest

from ai_fabric.http_limits import RequestSizeLimit


@pytest.mark.parametrize("headers", [[], [(b"content-length", b"1")]])
async def test_chunked_oversize_is_rejected_before_downstream_app(
    headers: list[tuple[bytes, bytes]],
) -> None:
    chunks = deque(
        [
            {"type": "http.request", "body": b"123", "more_body": True},
            {"type": "http.request", "body": b"456", "more_body": True},
            {"type": "http.request", "body": b"unread-tail", "more_body": False},
        ]
    )
    receive = AsyncMock(side_effect=lambda: chunks.popleft())
    send, application = AsyncMock(), AsyncMock()
    middleware = RequestSizeLimit(application, max_bytes=5)
    await middleware({"type": "http", "headers": headers}, receive, send)
    application.assert_not_awaited()
    assert receive.await_count == 2
    assert len(chunks) == 1
    messages = [call.args[0] for call in send.await_args_list]
    assert messages[0]["type"] == "http.response.start"
    assert messages[0]["status"] == 413
    assert json.loads(messages[1]["body"]) == {"detail": "request body too large"}


@pytest.mark.parametrize("bodies", [[b""], [b"12345"], [b"12", b"", b"345"]])
async def test_small_exact_limit_and_empty_body_forward_once(bodies: list[bytes]) -> None:
    chunks = deque(
        [
            {"type": "http.request", "body": body, "more_body": index < len(bodies) - 1}
            for index, body in enumerate(bodies)
        ]
        + [{"type": "http.disconnect"}]
    )
    receive = AsyncMock(side_effect=lambda: chunks.popleft())
    scope = {"type": "http"}
    send = AsyncMock()
    observed = []

    async def downstream(app_scope: object, buffered: object, app_send: object) -> None:
        assert app_scope is scope and app_send is send
        observed.append(await buffered())
        observed.append(await buffered())

    await RequestSizeLimit(downstream, max_bytes=5)(scope, receive, send)
    assert observed == [
        {"type": "http.request", "body": b"".join(bodies), "more_body": False},
        {"type": "http.disconnect"},
    ]
    assert receive.await_count == len(bodies) + 1
    send.assert_not_awaited()


async def test_disconnect_during_body_does_not_call_application() -> None:
    receive = AsyncMock(
        side_effect=[
            {"type": "http.request", "body": b"12", "more_body": True},
            {"type": "http.disconnect"},
        ]
    )
    send, application = AsyncMock(), AsyncMock()
    await RequestSizeLimit(application, max_bytes=5)({"type": "http"}, receive, send)
    assert receive.await_count == 2
    application.assert_not_awaited()
    send.assert_not_awaited()


@pytest.mark.parametrize("kind", ["websocket", "lifespan"])
async def test_non_http_scope_is_passed_through_unchanged(kind: str) -> None:
    scope = {"type": kind}
    receive, send, application = AsyncMock(), AsyncMock(), AsyncMock()
    await RequestSizeLimit(application, max_bytes=5)(scope, receive, send)
    application.assert_awaited_once_with(scope, receive, send)
    receive.assert_not_awaited()
    send.assert_not_awaited()
