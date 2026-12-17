"""Typed helpers for Context.dev rate-limit headers and error payloads.

Lives under ``src/context/dev/lib/``, which Stainless preserves across
regenerations. These functions do not change existing return types.
"""

from __future__ import annotations

import math
from typing import Any, cast
from datetime import datetime, timezone
from dataclasses import dataclass
from email.utils import parsedate_to_datetime
from collections.abc import Mapping

from .._exceptions import APIStatusError

__all__ = [
    "KEYLESS_ERROR_CODES",
    "ParsedAPIError",
    "RateLimitInfo",
    "parse_api_error",
    "parse_rate_limit_headers",
]

KEYLESS_ERROR_CODES: frozenset[str] = frozenset(
    {
        "KEYLESS_OPTION_REQUIRES_KEY",
        "KEYLESS_LIMIT_REACHED",
        "KEYLESS_UNAVAILABLE",
    }
)

_MIN_UNIX_TIMESTAMP = 0
_MAX_UNIX_TIMESTAMP = 253_402_300_799  # 9999-12-31T23:59:59Z


def _parse_non_negative_int(value: str | None) -> int | None:
    if value is None:
        return None
    stripped = value.strip()
    if not stripped:
        return None
    try:
        parsed = int(stripped)
    except ValueError:
        return None
    return parsed if parsed >= 0 else None


def _parse_unix_timestamp(value: str | None) -> datetime | None:
    timestamp = _parse_non_negative_int(value)
    if timestamp is None or timestamp > _MAX_UNIX_TIMESTAMP:
        return None
    try:
        return datetime.fromtimestamp(timestamp, tz=timezone.utc)
    except (OverflowError, OSError, ValueError):
        return None


def _parse_retry_after(value: str | None) -> float | None:
    if value is None:
        return None
    stripped = value.strip()
    if not stripped:
        return None
    try:
        seconds = float(stripped)
    except ValueError:
        seconds = None
    if seconds is not None:
        if not math.isfinite(seconds):
            return None
        return max(0.0, seconds)
    try:
        parsed = parsedate_to_datetime(stripped)
    except (TypeError, ValueError, OverflowError):
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return max(0.0, (parsed - datetime.now(timezone.utc)).total_seconds())


def _text(value: object) -> str | None:
    if not isinstance(value, str):
        return None
    stripped = value.strip()
    return stripped or None


@dataclass(frozen=True)
class RateLimitInfo:
    """Typed view of Context.dev rate-limit, credit, and tracing response headers."""

    limit: int | None = None
    remaining: int | None = None
    reset_at: datetime | None = None
    retry_after_seconds: float | None = None
    mode: str | None = None
    credits_used: int | None = None
    request_id: str | None = None

    @classmethod
    def from_headers(cls, headers: Mapping[str, str]) -> RateLimitInfo:
        lower = {key.lower(): value for key, value in headers.items()}
        return cls(
            limit=_parse_non_negative_int(lower.get("x-ratelimit-limit")),
            remaining=_parse_non_negative_int(lower.get("x-ratelimit-remaining")),
            reset_at=_parse_unix_timestamp(lower.get("x-ratelimit-reset")),
            retry_after_seconds=_parse_retry_after(lower.get("retry-after")),
            mode=_text(lower.get("x-ratelimit-mode")),
            credits_used=_parse_non_negative_int(lower.get("x-credits-used")),
            request_id=_text(lower.get("x-request-id")),
        )


def parse_rate_limit_headers(headers: Mapping[str, str]) -> RateLimitInfo:
    """Parse Context.dev rate-limit and request metadata headers."""
    return RateLimitInfo.from_headers(headers)


@dataclass(frozen=True)
class ParsedAPIError:
    """Structured metadata extracted from a Context.dev ``APIStatusError``."""

    status_code: int
    error_code: str | None
    request_id: str | None
    signup_url: str | None
    error_data: Mapping[str, Any] | None
    rate_limit: RateLimitInfo
    is_keyless_refusal: bool
    is_usage_exceeded: bool
    should_retry_hint: bool | None


def parse_api_error(exc: APIStatusError) -> ParsedAPIError:
    """Extract structured error fields from an ``APIStatusError`` without raising."""
    raw_body: object = exc.body
    body: Mapping[str, Any] = cast(Mapping[str, Any], raw_body) if isinstance(raw_body, Mapping) else {}
    error_code = body.get("error_code") if isinstance(body.get("error_code"), str) else None
    request_id = body.get("request_id") if isinstance(body.get("request_id"), str) else None
    signup_url = body.get("signup_url") if isinstance(body.get("signup_url"), str) else None
    raw_error_data = body.get("error_data")
    error_data = cast(Mapping[str, Any], raw_error_data) if isinstance(raw_error_data, Mapping) else None
    rate_limit = RateLimitInfo.from_headers(exc.response.headers)
    if request_id is None:
        request_id = rate_limit.request_id
    should_retry_hint = error_data.get("should_retry") if error_data is not None else None
    if not isinstance(should_retry_hint, bool):
        should_retry_hint = None
    return ParsedAPIError(
        status_code=exc.status_code,
        error_code=error_code,
        request_id=request_id,
        signup_url=signup_url,
        error_data=error_data,
        rate_limit=rate_limit,
        is_keyless_refusal=error_code in KEYLESS_ERROR_CODES,
        is_usage_exceeded=exc.status_code == 402 or error_code == "USAGE_EXCEEDED",
        should_retry_hint=should_retry_hint,
    )
