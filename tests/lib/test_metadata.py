from __future__ import annotations

from datetime import datetime, timezone

import httpx

from context.dev import RateLimitError
from context.dev.lib.metadata import parse_api_error, parse_rate_limit_headers


def _error(status: int, *, body: object, headers: dict[str, str] | None = None) -> RateLimitError:
    request = httpx.Request("POST", "https://api.context.dev/v1/web/scrape")
    response = httpx.Response(status, headers=headers or {}, json=body if isinstance(body, dict) else None, request=request)
    if not isinstance(body, dict):
        response = httpx.Response(status, headers=headers or {}, text="plain error", request=request)
    return RateLimitError("failed", response=response, body=body)


def test_parse_rate_limit_headers_keyless_window() -> None:
    info = parse_rate_limit_headers(
        {
            "X-RateLimit-Limit": "30",
            "X-RateLimit-Remaining": "4",
            "X-RateLimit-Reset": "1767225600",
            "Retry-After": "12",
            "X-RateLimit-Mode": "keyless",
            "X-Credits-Used": "1",
            "X-Request-Id": "req-1",
        }
    )
    assert info.limit == 30
    assert info.remaining == 4
    assert info.reset_at == datetime.fromtimestamp(1767225600, tz=timezone.utc)
    assert info.retry_after_seconds == 12.0
    assert info.mode == "keyless"
    assert info.credits_used == 1
    assert info.request_id == "req-1"


def test_parse_rate_limit_headers_rejects_malformed_values() -> None:
    info = parse_rate_limit_headers(
        {
            "X-RateLimit-Limit": "-10",
            "x-ratelimit-remaining": "abc",
            "X-RateLimit-Reset": "99999999999999999999",
            "Retry-After": "-42",
            "X-Credits-Used": "-1",
            "X-Request-Id": "  req-123  ",
        }
    )
    assert info.limit is None
    assert info.remaining is None
    assert info.reset_at is None
    assert info.retry_after_seconds == 0.0
    assert info.credits_used is None
    assert info.request_id == "req-123"


def test_parse_api_error_keyless_and_usage() -> None:
    keyless = _error(
        429,
        headers={"x-request-id": "hdr-1", "x-ratelimit-remaining": "0"},
        body={
            "error_code": "KEYLESS_LIMIT_REACHED",
            "signup_url": "https://www.context.dev/signup",
            "error_data": {"should_retry": False},
        },
    )
    parsed = parse_api_error(keyless)
    assert parsed.error_code == "KEYLESS_LIMIT_REACHED"
    assert parsed.request_id == "hdr-1"
    assert parsed.is_keyless_refusal is True
    assert parsed.should_retry_hint is False
    assert parsed.rate_limit.remaining == 0

    usage = _error(402, body={"error_code": "USAGE_EXCEEDED", "request_id": "req-402"})
    usage_parsed = parse_api_error(usage)
    assert usage_parsed.is_usage_exceeded is True
    assert usage_parsed.request_id == "req-402"
    assert usage_parsed.is_keyless_refusal is False


def test_parse_api_error_non_dict_body() -> None:
    parsed = parse_api_error(_error(500, body="plain error"))
    assert parsed.status_code == 500
    assert parsed.error_code is None
    assert parsed.error_data is None
