# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import datetime
from typing import List, Union
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "ClientSearchParams",
    "Index",
    "IndexSearchWebIndex",
    "IndexSearchWebIndexDate",
    "IndexSearchWebIndexHighlights",
    "IndexSearchNewsIndex",
    "IndexSearchNewsIndexDate",
    "IndexSearchNewsIndexHighlights",
    "IndexSearchScholarIndex",
    "IndexSearchScholarIndexDate",
    "IndexSearchPeopleIndex",
    "IndexSearchCompaniesIndex",
    "TimeoutOpts",
]


class ClientSearchParams(TypedDict, total=False):
    query: Required[str]
    """What to search for, in plain language."""

    cursor: str
    """
    Send the previous page's `next_cursor` with the same `query`, `index`, and
    `limit` to fetch the next page.
    """

    index: Index
    """Where to search.

    `id` picks the index; the other fields are that index's filters. Defaults to
    `{ "id": "web" }`.
    """

    limit: int
    """Results per page."""

    policies: SequenceNotStr[str]
    """Access policy IDs to apply; each URL must pass all of them.

    Requires access policies enabled for your organization; otherwise returns
    `ACCESS_POLICIES_NOT_ENABLED`.
    """

    tags: SequenceNotStr[str]
    """Labels for this request.

    Filter usage and request logs by them in the dashboard or with `GET /org/logs`.
    """

    timeout_opts: Annotated[TimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """Request deadline. The request fails with 408 when it passes."""

    zdr: Literal["enabled", "disabled"]
    """`enabled` turns on zero data retention.

    Returns 403 `ZDR_NOT_ENABLED` unless your organization has ZDR.
    """


_IndexSearchWebIndexDateReservedKeywords = TypedDict(
    "_IndexSearchWebIndexDateReservedKeywords",
    {
        "from": Union[Union[str, datetime.date], Union[str, datetime.datetime]],
    },
    total=False,
)


class IndexSearchWebIndexDate(_IndexSearchWebIndexDateReservedKeywords, total=False):
    """Publish date range. Pages with no known publish date are left out."""

    to: Annotated[Union[Union[str, datetime.date], Union[str, datetime.datetime]], PropertyInfo(format="iso8601")]
    """Latest publish date, inclusive, as an ISO 8601 date or date-time.

    A date alone includes that whole day (UTC).
    """


class IndexSearchWebIndexHighlights(TypedDict, total=False):
    """Also return the passages of each result that best match your query.

    Send `{}` for the defaults.
    """

    max_characters: Annotated[int, PropertyInfo(alias="maxCharacters")]
    """Maximum combined length of the passages per result, in characters."""


class IndexSearchWebIndex(TypedDict, total=False):
    id: Required[Literal["web"]]
    """The open web: pages, articles, papers, and docs. Queries up to 500 characters."""

    date: IndexSearchWebIndexDate
    """Publish date range. Pages with no known publish date are left out."""

    exclude_domains: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludeDomains")]
    """Leave out results from these domains, such as `pinterest.com`."""

    highlights: IndexSearchWebIndexHighlights
    """Also return the passages of each result that best match your query.

    Send `{}` for the defaults.
    """

    include_domains: Annotated[SequenceNotStr[str], PropertyInfo(alias="includeDomains")]
    """Only return results from these domains, such as `arxiv.org`."""

    languages: List[
        Literal[
            "am",
            "ar",
            "az",
            "be",
            "bg",
            "bn",
            "ca",
            "ceb",
            "cs",
            "cy",
            "da",
            "de",
            "el",
            "en",
            "es",
            "et",
            "eu",
            "fa",
            "fi",
            "fr",
            "gu",
            "ha",
            "haw",
            "he",
            "hi",
            "hr",
            "hu",
            "hy",
            "id",
            "is",
            "it",
            "ja",
            "ka",
            "kk",
            "kn",
            "ko",
            "ku",
            "ky",
            "lo",
            "lt",
            "lv",
            "mk",
            "ml",
            "mn",
            "mr",
            "ms",
            "ne",
            "nl",
            "no",
            "or",
            "pa",
            "pl",
            "ps",
            "pt",
            "ro",
            "ru",
            "sk",
            "sl",
            "so",
            "sq",
            "sr",
            "sv",
            "sw",
            "ta",
            "te",
            "th",
            "tl",
            "tr",
            "uk",
            "ur",
            "uz",
            "vi",
            "yo",
            "zh",
        ]
    ]
    """Only return results in these languages, as codes such as `en` or `de`."""


_IndexSearchNewsIndexDateReservedKeywords = TypedDict(
    "_IndexSearchNewsIndexDateReservedKeywords",
    {
        "from": Union[Union[str, datetime.date], Union[str, datetime.datetime]],
    },
    total=False,
)


class IndexSearchNewsIndexDate(_IndexSearchNewsIndexDateReservedKeywords, total=False):
    """Publish date range."""

    to: Annotated[Union[Union[str, datetime.date], Union[str, datetime.datetime]], PropertyInfo(format="iso8601")]
    """Latest publish date, inclusive, as an ISO 8601 date or date-time.

    A date alone includes that whole day (UTC).
    """


class IndexSearchNewsIndexHighlights(TypedDict, total=False):
    """Also return the passages of each result that best match your query.

    Send `{}` for the defaults.
    """

    max_characters: Annotated[int, PropertyInfo(alias="maxCharacters")]
    """Maximum combined length of the passages per result, in characters."""


class IndexSearchNewsIndex(TypedDict, total=False):
    """
    Use at most one of `includeDomains`, `countries`, `languages`, or `types`, optionally with `date`.
    """

    id: Required[Literal["news"]]
    """News articles from publishers worldwide. Queries up to 500 characters."""

    countries: List[
        Literal[
            "ae",
            "ar",
            "au",
            "ca",
            "cg",
            "ch",
            "cl",
            "cz",
            "de",
            "fi",
            "fr",
            "gb",
            "hk",
            "il",
            "in",
            "jp",
            "kr",
            "mx",
            "ng",
            "nl",
            "pk",
            "qa",
            "sa",
            "se",
            "sg",
            "us",
            "za",
        ]
    ]
    """
    Only return articles from publishers in these countries (up to 3), as ISO 3166-1
    alpha-2 codes such as `us`.
    """

    date: IndexSearchNewsIndexDate
    """Publish date range."""

    highlights: IndexSearchNewsIndexHighlights
    """Also return the passages of each result that best match your query.

    Send `{}` for the defaults.
    """

    include_domains: Annotated[SequenceNotStr[str], PropertyInfo(alias="includeDomains")]
    """
    Only return articles from these publisher domains (up to 3), such as
    `reuters.com`.
    """

    languages: List[
        Literal[
            "am",
            "ar",
            "az",
            "be",
            "bg",
            "bn",
            "ca",
            "ceb",
            "cs",
            "cy",
            "da",
            "de",
            "el",
            "en",
            "es",
            "et",
            "eu",
            "fa",
            "fi",
            "fr",
            "gu",
            "ha",
            "haw",
            "he",
            "hi",
            "hr",
            "hu",
            "hy",
            "id",
            "is",
            "it",
            "ja",
            "ka",
            "kk",
            "kn",
            "ko",
            "ku",
            "ky",
            "lo",
            "lt",
            "lv",
            "mk",
            "ml",
            "mn",
            "mr",
            "ms",
            "ne",
            "nl",
            "no",
            "or",
            "pa",
            "pl",
            "ps",
            "pt",
            "ro",
            "ru",
            "sk",
            "sl",
            "so",
            "sq",
            "sr",
            "sv",
            "sw",
            "ta",
            "te",
            "th",
            "tl",
            "tr",
            "uk",
            "ur",
            "uz",
            "vi",
            "yo",
            "zh",
        ]
    ]
    """Only return articles in these languages (up to 3), as codes such as `en`."""

    types: List[Literal["editorial", "press_release", "regulatory_filing", "advisory"]]
    """Only return these types of coverage (up to 3), such as `press_release`."""


_IndexSearchScholarIndexDateReservedKeywords = TypedDict(
    "_IndexSearchScholarIndexDateReservedKeywords",
    {
        "from": Union[Union[str, datetime.date], Union[str, datetime.datetime]],
    },
    total=False,
)


class IndexSearchScholarIndexDate(_IndexSearchScholarIndexDateReservedKeywords, total=False):
    """Publication date range. Undated papers are left out."""

    to: Annotated[Union[Union[str, datetime.date], Union[str, datetime.datetime]], PropertyInfo(format="iso8601")]
    """Latest publish date, inclusive, as an ISO 8601 date or date-time.

    A date alone includes that whole day (UTC).
    """


class IndexSearchScholarIndex(TypedDict, total=False):
    id: Required[Literal["scholar"]]
    """Research papers. Queries up to 500 characters."""

    date: IndexSearchScholarIndexDate
    """Publication date range. Undated papers are left out."""

    sort: Literal["relevance", "date_desc"]
    """
    `relevance` puts the closest matches first; `date_desc` puts the newest papers
    first, with undated papers last. Both orders apply to the top 250 matches.
    """


class IndexSearchPeopleIndex(TypedDict, total=False):
    id: Required[Literal["people"]]
    """Professional profiles, matched on role, company, and background."""

    mode: Literal["fast", "ultra"]
    """
    `fast` matches on role, location, and background in seconds, with queries up to
    500 characters. `ultra` checks every person against each part of your query,
    adds a `match` score, and takes queries up to 5000 characters; it can take up to
    30 seconds.
    """


class IndexSearchCompaniesIndex(TypedDict, total=False):
    id: Required[Literal["companies"]]
    """Company profiles with industry, size, and location."""

    mode: Literal["fast", "ultra"]
    """`fast` returns in about 2 seconds, with queries up to 500 characters.

    `ultra` checks every company against each part of your query and takes queries
    up to 5000 characters; it can take up to 20 seconds.
    """


Index: TypeAlias = Union[
    IndexSearchWebIndex,
    IndexSearchNewsIndex,
    IndexSearchScholarIndex,
    IndexSearchPeopleIndex,
    IndexSearchCompaniesIndex,
]


class TimeoutOpts(TypedDict, total=False):
    """Request deadline. The request fails with 408 when it passes."""

    milliseconds: Required[int]
    """Deadline in milliseconds."""

    behavior: Literal["fail"]
    """Only `fail` is supported: the request returns 408 at the deadline."""
