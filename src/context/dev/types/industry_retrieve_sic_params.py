# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["IndustryRetrieveSicParams", "TimeoutOpts"]


class IndustryRetrieveSicParams(TypedDict, total=False):
    input: Required[str]
    """Domain or name of the company to classify."""

    max_results: Annotated[int, PropertyInfo(alias="maxResults")]
    """Maximum number of codes to return, from 1 to 10. Defaults to 5."""

    min_results: Annotated[int, PropertyInfo(alias="minResults")]
    """Minimum number of codes to return. Defaults to 1."""

    tags: SequenceNotStr[str]
    """Comma-separated labels, such as `production,team-alpha`.

    Filter usage and logs by them.
    """

    timeout_opts: Annotated[TimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """How long to wait, and what to return when time runs out."""

    type: Literal["original_sic", "latest_sec"]
    """SIC list to use: `original_sic` (1987) or `latest_sec` (the current SEC list)."""

    zdr: Literal["enabled", "disabled"]
    """`enabled` turns on zero data retention.

    Returns 403 `ZDR_NOT_ENABLED` unless your organization has ZDR.
    """


class TimeoutOpts(TypedDict, total=False):
    """How long to wait, and what to return when time runs out."""

    milliseconds: Required[int]
    """Time limit in milliseconds."""

    behavior: Literal["fail", "return-partial"]
    """`fail` returns 408 at the deadline.

    `return-partial` returns whatever finished in time.
    """
