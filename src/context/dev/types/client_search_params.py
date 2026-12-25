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
    "Swarm",
    "TimeoutOpts",
]


class ClientSearchParams(TypedDict, total=False):
    query: Required[str]
    """What to search for, in plain language.

    Up to 500 characters, or 5000 in `ultra` mode.
    """

    cursor: str
    """`next_cursor` from the previous page.

    Keep the same `query`, `index`, and `limit`. Not available on `web`, which
    returns every result in one page.
    """

    index: Index
    """
    What to search: `web`, `news`, `scholar`, `people`, or `companies`, each with
    its own filters. Defaults to `web`.
    """

    limit: int
    """Results per page."""

    policies: SequenceNotStr[str]
    """IDs of access policies to apply.

    A URL must pass all of them. Access policies must be enabled for your
    organization.
    """

    swarm: Swarm
    """Return only results not yet claimed by this swarm in the last 24 hours.

    Requires authentication and is unavailable with zero data retention.
    """

    tags: SequenceNotStr[str]
    """Labels for this request.

    Filter usage and logs by them in the dashboard or with `GET /org/logs`.
    """

    timeout_opts: Annotated[TimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """Time limit for the request. It fails with 408 when time runs out."""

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
    """Latest publish date, such as `2026-11-30`.

    A date alone includes that whole day (UTC).
    """


class IndexSearchWebIndexHighlights(TypedDict, total=False):
    """Also return the passages that best match your query.

    Send `{}` for the defaults. Adds 1 credit per 10 results.
    """

    max_characters: Annotated[int, PropertyInfo(alias="maxCharacters")]
    """Maximum combined length of the passages per result, in characters."""


class IndexSearchWebIndex(TypedDict, total=False):
    id: Required[Literal["web"]]
    """The entire internet: pages, articles, papers, and docs.

    1 credit per 10 results.
    """

    date: IndexSearchWebIndexDate
    """Publish date range. Pages with no known publish date are left out."""

    exclude_domains: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludeDomains")]
    """Leave out results from these domains, such as `pinterest.com`."""

    highlights: IndexSearchWebIndexHighlights
    """Also return the passages that best match your query.

    Send `{}` for the defaults. Adds 1 credit per 10 results.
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
    """Latest publish date, such as `2026-11-30`.

    A date alone includes that whole day (UTC).
    """


class IndexSearchNewsIndexHighlights(TypedDict, total=False):
    """Also return the passages that best match your query.

    Send `{}` for the defaults. Adds 1 credit per 10 results.
    """

    max_characters: Annotated[int, PropertyInfo(alias="maxCharacters")]
    """Maximum combined length of the passages per result, in characters."""


class IndexSearchNewsIndex(TypedDict, total=False):
    """
    Filter by one of `includeDomains`, `countries`, `languages`, or `types`, plus an optional `date`.
    """

    id: Required[Literal["news"]]
    """News articles from publishers worldwide. 1 credit per 10 results."""

    countries: List[
        Literal[
            "ae",
            "ar",
            "au",
            "bg",
            "br",
            "ca",
            "cg",
            "ch",
            "cl",
            "cn",
            "cz",
            "de",
            "fi",
            "fr",
            "gb",
            "hk",
            "ie",
            "il",
            "in",
            "it",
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
            "tr",
            "ua",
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
    """Also return the passages that best match your query.

    Send `{}` for the defaults. Adds 1 credit per 10 results.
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
    """Latest publish date, such as `2026-11-30`.

    A date alone includes that whole day (UTC).
    """


class IndexSearchScholarIndex(TypedDict, total=False):
    id: Required[Literal["scholar"]]
    """Research papers from arXiv, Europe PMC, bioRxiv, medRxiv, ChemRxiv and PubMed.

    1 credit per 10 results.
    """

    date: IndexSearchScholarIndexDate
    """Publication date range. Undated papers are left out."""

    sort: Literal["relevance", "date_desc"]
    """`relevance` puts the closest matches first.

    `date_desc` puts the newest first and undated papers last. Both cover the top
    250 matches.
    """


class IndexSearchPeopleIndex(TypedDict, total=False):
    id: Required[Literal["people"]]
    """1 billion professional profiles.

    10 credits per 10 results, or 50 in `ultra` mode.
    """

    mode: Literal["fast", "ultra"]
    """`fast` matches role, location, and background in seconds.

    `ultra` checks every person against each part of your query and adds a `match`
    score; it can take up to 30 seconds.
    """


class IndexSearchCompaniesIndex(TypedDict, total=False):
    id: Required[Literal["companies"]]
    """100 million company profiles. 2 credits per 10 results, or 10 in `ultra` mode."""

    mode: Literal["fast", "ultra"]
    """`fast` returns in about 2 seconds.

    `ultra` checks every company against each part of your query; it can take up to
    20 seconds.
    """


Index: TypeAlias = Union[
    IndexSearchWebIndex,
    IndexSearchNewsIndex,
    IndexSearchScholarIndex,
    IndexSearchPeopleIndex,
    IndexSearchCompaniesIndex,
]


class Swarm(TypedDict, total=False):
    """Return only results not yet claimed by this swarm in the last 24 hours.

    Requires authentication and is unavailable with zero data retention.
    """

    id: Required[str]
    """Share this ID across agents in the same organization.

    Use a new ID for each research run.
    """


class TimeoutOpts(TypedDict, total=False):
    """Time limit for the request. It fails with 408 when time runs out."""

    milliseconds: Required[int]
    """Time limit in milliseconds."""

    behavior: Literal["fail"]
    """Only `fail` is supported: the request returns 408 at the deadline."""
