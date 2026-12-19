# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["WebMapURLsResponse", "CacheMetadata", "URL", "KeyMetadata"]


class CacheMetadata(BaseModel):
    """Cache status of this response."""

    age_ms: int
    """Age of the cached data, in milliseconds. `0` for `miss` and `zdr`."""

    status: Literal["hit", "miss", "zdr"]
    """
    `hit` when served from cache, `miss` when fetched fresh, `zdr` when zero data
    retention bypassed the cache.
    """


class URL(BaseModel):
    url: str
    """Page URL."""

    description: Optional[str] = None
    """Page description, when available."""

    keywords: Optional[List[str]] = None
    """Keywords from the page's `keywords` meta tag."""

    language: Optional[str] = None
    """Page language, when available."""

    title: Optional[str] = None
    """Page title, when available."""


class KeyMetadata(BaseModel):
    """Credits this request used and your remaining balance."""

    credits_consumed: int
    """Credits charged for this request."""

    credits_remaining: int
    """Credits your organization has left after this request."""

    burst: Optional[bool] = None
    """
    True when this request ran above the normal concurrency limit at 2× the usual
    credit cost.
    """


class WebMapURLsResponse(BaseModel):
    cache_metadata: CacheMetadata
    """Cache status of this response."""

    domain: str
    """Normalized domain that was mapped."""

    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    success: Literal[True]
    """Always `true` on success."""

    urls: List[URL]
    """URLs found on the domain, with page metadata when available."""

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""

    partial: Optional[bool] = None
    """
    `true` when time ran out with `return-partial`, so only the results that
    finished are included.
    """
