# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["BatchListParams"]


class BatchListParams(TypedDict, total=False):
    cursor: str
    """Cursor from the previous page's `next_cursor`. Omit for the first page."""

    limit: int
    """Maximum number of batches to return per page."""

    q: str
    """Text to search for in batch IDs, start URLs, sitemap domains, and tags."""

    search_type: Literal["exact", "prefix"]
    """How `q` matches.

    `prefix` (default) matches the start of a term, for search as you type. `exact`
    matches whole terms.
    """

    status: Literal["pending", "queued", "running", "cancelling", "completed", "cancelled", "failed"]
    """Filter by batch status."""

    tags: Union[str, SequenceNotStr[str]]
    """Comma-separated tags. Returns batches that have any of them."""
