# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["WebAnswersParams", "Controls", "TimeoutOpts"]


class WebAnswersParams(TypedDict, total=False):
    task: Required[str]
    """What to research, in plain language, up to 2000 characters.

    Add domains or URLs to focus the research.
    """

    controls: Controls
    """Choose which sites the research can use."""

    json_format: Dict[str, object]
    """Example of the answer you want back, not a JSON Schema.

    Values that can't be found come back as `null`. Up to 8 levels deep, 500 values,
    and 16,000 characters. Defaults to `{ "result": "" }`.
    """

    mode: Literal["fast", "ultra"]
    """`fast` (10 credits) answers quickly, in up to 30 seconds.

    `ultra` (100 credits, the default) reads more sources for deeper research, in up
    to 50 seconds.
    """

    policies: SequenceNotStr[str]
    """IDs of access policies to apply.

    A URL must pass all of them. Access policies must be enabled for your
    organization.
    """

    tags: SequenceNotStr[str]
    """Labels for this request.

    Filter usage and logs by them in the dashboard or with `GET /org/logs`.
    """

    timeout_opts: Annotated[TimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """How long to wait, and what to return when time runs out."""

    zdr: Literal["enabled", "disabled"]
    """`enabled` turns on zero data retention.

    Returns 403 `ZDR_NOT_ENABLED` unless your organization has ZDR.
    """


class Controls(TypedDict, total=False):
    """Choose which sites the research can use."""

    exclude_sources: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludeSources")]
    """Never use these sites, sections, or pages. Same format as `sources`."""

    sources: SequenceNotStr[str]
    """Only use these sites, sections, or pages.

    `example.com` covers the whole site and its subdomains, `example.com/docs` one
    section, and `example.com/docs/setup.html` one page.
    """


class TimeoutOpts(TypedDict, total=False):
    """How long to wait, and what to return when time runs out."""

    milliseconds: Required[int]
    """Time limit in milliseconds."""

    behavior: Literal["fail", "return-partial"]
    """`fail` returns 408 at the deadline.

    `return-partial` returns whatever finished in time.
    """
