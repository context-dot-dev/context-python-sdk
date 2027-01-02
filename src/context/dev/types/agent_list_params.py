# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["AgentListParams"]


class AgentListParams(TypedDict, total=False):
    cursor: str
    """Cursor from the previous page's `next_cursor`. Omit for the first page."""

    limit: int
    """Maximum number of runs to return per page."""

    search: str
    """Case-insensitive text in the task or a tag.

    Each request checks up to 100 runs after other filters. Follow next_cursor even
    if a page is empty.
    """

    status: Literal["queued", "running", "cancelling", "completed", "incomplete", "cancelled", "failed"]
    """Only return runs with this status."""

    tags: Union[str, SequenceNotStr[str]]
    """Comma-separated tags. Returns runs that have any of them."""
