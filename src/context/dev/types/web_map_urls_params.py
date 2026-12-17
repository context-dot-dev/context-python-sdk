# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["WebMapURLsParams", "CustomProxy", "TimeoutOpts"]


class WebMapURLsParams(TypedDict, total=False):
    domain: Required[str]
    """Domain to map, such as `stripe.com`."""

    custom_proxy: Annotated[CustomProxy, PropertyInfo(alias="customProxy")]
    """Your own HTTP proxy. The site is fetched only through it, uncached."""

    exclude_url_regex: Annotated[str, PropertyInfo(alias="excludeUrlRegex")]
    """Leave out URLs matching this regex, even when they match `urlRegex`."""

    headers: Dict[str, str]
    """HTTP headers to send to the site.

    Credentials such as `Cookie` or `Authorization` skip the cache.
    """

    include_subdomains: Annotated[bool, PropertyInfo(alias="includeSubdomains")]
    """Include URLs on subdomains."""

    max_age_ms: Annotated[Optional[int], PropertyInfo(alias="maxAgeMs")]
    """Maximum age of a cached result, in milliseconds.

    `0` always fetches fresh. Defaults to 2 days.
    """

    max_links: Annotated[int, PropertyInfo(alias="maxLinks")]
    """Maximum number of URLs to return."""

    policies: SequenceNotStr[str]
    """Comma-separated IDs of access policies to apply.

    A URL must pass all of them. Access policies must be enabled for your
    organization.
    """

    search: str
    """Topic or phrase to look for.

    Returns matching URLs, most relevant first. Adds 1 credit.
    """

    sitemap_url: Annotated[str, PropertyInfo(alias="sitemapUrl")]
    """Use this sitemap instead of discovering one.

    Must be on the domain or a subdomain.
    """

    tags: SequenceNotStr[str]
    """Comma-separated labels, such as `production,team-alpha`.

    Filter usage and logs by them.
    """

    timeout_opts: Annotated[TimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """How long to wait, and what to return when time runs out."""

    url_regex: Annotated[str, PropertyInfo(alias="urlRegex")]
    """Only return URLs matching this regex. Only matches count toward `maxLinks`."""

    zdr: Literal["enabled", "disabled"]
    """`enabled` turns on zero data retention.

    Returns 403 `ZDR_NOT_ENABLED` unless your organization has ZDR.
    """


class CustomProxy(TypedDict, total=False):
    """Your own HTTP proxy. The site is fetched only through it, uncached."""

    host: Required[str]
    """Public hostname or IPv4 address of the proxy, without protocol or port."""

    port: Required[int]
    """Port the proxy listens on, from 1 to 65535."""

    password: str
    """Password for proxy authentication, if it needs one."""

    username: str
    """Username for proxy authentication, if it needs one."""


class TimeoutOpts(TypedDict, total=False):
    """How long to wait, and what to return when time runs out."""

    milliseconds: Required[int]
    """Time limit in milliseconds."""

    behavior: Literal["fail", "return-partial"]
    """`fail` returns 408 at the deadline.

    `return-partial` returns whatever finished in time.
    """
