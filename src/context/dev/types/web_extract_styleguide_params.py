# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["WebExtractStyleguideParams", "TimeoutOpts"]


class WebExtractStyleguideParams(TypedDict, total=False):
    color_scheme: Annotated[Literal["light", "dark"], PropertyInfo(alias="colorScheme")]
    """Emulate a light or dark color scheme. Each scheme is cached separately."""

    direct_url: Annotated[str, PropertyInfo(alias="directUrl")]
    """Exact page URL to analyze. Provide either `domain` or `directUrl`, not both."""

    domain: str
    """Domain to analyze, such as `stripe.com`.

    Provide either `domain` or `directUrl`, not both.
    """

    max_age_ms: Annotated[Optional[int], PropertyInfo(alias="maxAgeMs")]
    """Maximum age of a cached result, in milliseconds.

    `0` always fetches fresh. Defaults to 90 days, capped at 1 year.
    """

    policies: SequenceNotStr[str]
    """Comma-separated IDs of access policies to apply.

    A URL must pass all of them. Access policies must be enabled for your
    organization.
    """

    tags: SequenceNotStr[str]
    """Comma-separated labels, such as `production,team-alpha`.

    Filter usage and logs by them.
    """

    timeout_opts: Annotated[TimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """How long to wait, and what to return when time runs out."""

    zdr: Literal["enabled", "disabled"]
    """
    `enabled` keeps this request out of logs and traces, and its content out of
    usage logs. Brand data and hosted assets may still be stored. Needs ZDR on your
    organization, or returns 403 `ZDR_NOT_ENABLED`.
    """


class TimeoutOpts(TypedDict, total=False):
    """How long to wait, and what to return when time runs out."""

    milliseconds: Required[int]
    """Time limit in milliseconds."""

    behavior: Literal["fail", "return-partial"]
    """`fail` returns 408 at the deadline.

    `return-partial` returns whatever finished in time. `return-partial` requires at
    least 5000 ms. On `POST /web/scrape`, a single late output fails with
    `REQUEST_TIMEOUT` inside a 200 response either way.
    """
