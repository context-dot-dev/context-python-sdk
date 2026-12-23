# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel

__all__ = [
    "SearchResponse",
    "Result",
    "ResultEntity",
    "ResultEntitySearchCompanyEntity",
    "ResultEntitySearchCompanyEntityEmployees",
    "ResultEntitySearchCompanyEntityFunding",
    "ResultEntitySearchCompanyEntityFundingRound",
    "ResultEntitySearchCompanyEntityFundingLatestRound",
    "ResultEntitySearchCompanyEntityHeadquarters",
    "ResultEntitySearchCompanyEntityRevenue",
    "ResultEntitySearchCompanyEntitySocials",
    "ResultEntitySearchPersonEntity",
    "ResultEntitySearchPersonEntityLocation",
    "ResultEntitySearchPersonEntityMatch",
    "ResultEntitySearchPersonEntityRole",
    "ResultEntitySearchPersonEntityRoleCompany",
    "ResultEntitySearchPaperEntity",
    "KeyMetadata",
    "Swarm",
]


class ResultEntitySearchCompanyEntityEmployees(BaseModel):
    """Employee headcount, as an exact count, a range, or both."""

    count: Optional[int] = None
    """Exact employee count. `null` when unknown."""

    max: Optional[int] = None
    """Upper bound of the headcount range. `null` for open-ended ranges."""

    min: Optional[int] = None
    """Lower bound of the headcount range."""


class ResultEntitySearchCompanyEntityFundingRound(BaseModel):
    date: str
    """Announcement date, as `YYYY-MM-DD`."""

    type: str
    """Round type, such as `seed` or `series_b`."""

    amount_usd: Optional[int] = None
    """Round size in US dollars. `null` when not available."""

    phase: Optional[Literal["initial", "extension"]] = None
    """Whether the round is the `initial` financing or an `extension`.

    `null` when unknown.
    """


class ResultEntitySearchCompanyEntityFundingLatestRound(BaseModel):
    """Most recent round of known type. `null` when unknown."""

    date: str
    """Announcement date, as `YYYY-MM-DD`."""

    type: str
    """Round type, such as `seed` or `series_b`."""

    amount_usd: Optional[int] = None
    """Round size in US dollars. `null` when not available."""


class ResultEntitySearchCompanyEntityFunding(BaseModel):
    """Funding history."""

    round_count: int
    """Number of rounds, including those of unknown type."""

    rounds: List[ResultEntitySearchCompanyEntityFundingRound]
    """Rounds of known type. Only the latest round can include an amount."""

    latest_round: Optional[ResultEntitySearchCompanyEntityFundingLatestRound] = None
    """Most recent round of known type. `null` when unknown."""

    stage: Optional[str] = None
    """Current funding stage, such as `series_b`. `null` when unknown."""

    total_usd: Optional[int] = None
    """Total disclosed funding in US dollars, including amounts missing from `rounds`."""


class ResultEntitySearchCompanyEntityHeadquarters(BaseModel):
    """Where the company is headquartered."""

    city: Optional[str] = None
    """City."""

    country_code: Optional[str] = None
    """ISO 3166-1 alpha-2 country code, such as `US`."""

    postal_code: Optional[str] = None
    """Postal code."""

    region: Optional[str] = None
    """State or region."""

    street_address: Optional[str] = None
    """Street address."""


class ResultEntitySearchCompanyEntityRevenue(BaseModel):
    """Estimated annual revenue range, in US dollars."""

    max_usd: Optional[int] = None
    """High end of the annual revenue estimate, in US dollars."""

    min_usd: Optional[int] = None
    """Low end of the annual revenue estimate, in US dollars."""


class ResultEntitySearchCompanyEntitySocials(BaseModel):
    """Social profiles of the company."""

    crunchbase: Optional[str] = None
    """Crunchbase profile URL. `null` when unknown."""

    facebook: Optional[str] = None
    """Facebook page URL. `null` when unknown."""

    github: Optional[str] = None
    """GitHub organization URL. `null` when unknown."""

    instagram: Optional[str] = None
    """Instagram profile URL. `null` when unknown."""

    linkedin: Optional[str] = None
    """LinkedIn page URL. `null` when unknown."""

    wellfound: Optional[str] = None
    """Wellfound profile URL. `null` when unknown."""

    x: Optional[str] = None
    """X (Twitter) profile URL. `null` when unknown."""

    youtube: Optional[str] = None
    """YouTube channel URL. `null` when unknown."""


class ResultEntitySearchCompanyEntity(BaseModel):
    """A company, with any business details available."""

    name: str
    """Company name or, if unavailable, its domain."""

    relation: Literal["self", "mention"]
    """`self` describes the result itself.

    `mention` is something the result references.
    """

    type: Literal["company"]
    """Always `company`."""

    id: Optional[str] = None
    """Stable ID of the record.

    Always present for `self`; missing for mentions that couldn't be matched.
    """

    description: Optional[str] = None
    """What the company does."""

    domain: Optional[str] = None
    """Website domain of the company."""

    employees: Optional[ResultEntitySearchCompanyEntityEmployees] = None
    """Employee headcount, as an exact count, a range, or both."""

    founded_year: Optional[int] = None
    """Year the company was founded."""

    funding: Optional[ResultEntitySearchCompanyEntityFunding] = None
    """Funding history."""

    headquarters: Optional[ResultEntitySearchCompanyEntityHeadquarters] = None
    """Where the company is headquartered."""

    industries: Optional[List[str]] = None
    """Industries the company operates in."""

    operating_status: Optional[str] = None
    """Operating status, such as `active`, `acquired`, or `closed`."""

    organization_type: Optional[str] = None
    """Company type, such as `public_company` or `privately_held`."""

    revenue: Optional[ResultEntitySearchCompanyEntityRevenue] = None
    """Estimated annual revenue range, in US dollars."""

    socials: Optional[ResultEntitySearchCompanyEntitySocials] = None
    """Social profiles of the company."""

    stock_symbols: Optional[List[str]] = None
    """Known stock listings and ticker symbols."""


class ResultEntitySearchPersonEntityLocation(BaseModel):
    """Where the person lives."""

    city: Optional[str] = None
    """City."""

    country_code: Optional[str] = None
    """ISO 3166-1 alpha-2 country code, such as `US`."""

    region: Optional[str] = None
    """State or region."""


class ResultEntitySearchPersonEntityMatch(BaseModel):
    """How well the person matches the query. Returned only in `ultra` mode."""

    confidence: float
    """How well the person matches the query, from 0 to 1."""


class ResultEntitySearchPersonEntityRoleCompany(BaseModel):
    """Current employer. `null` when unknown."""

    domain: Optional[str] = None
    """Website domain of the company."""

    name: Optional[str] = None
    """Company name."""


class ResultEntitySearchPersonEntityRole(BaseModel):
    """The person's current role."""

    company: Optional[ResultEntitySearchPersonEntityRoleCompany] = None
    """Current employer. `null` when unknown."""

    functions: List[str]
    """Areas of responsibility, such as `sales`."""

    seniority: Optional[str] = None
    """Seniority level, such as `executive`."""

    started_on: Optional[str] = None
    """When the role started, as `YYYY-MM-DD`."""

    title: Optional[str] = None
    """Job title."""


class ResultEntitySearchPersonEntity(BaseModel):
    """A person, with any professional details available."""

    name: str
    """Full name."""

    relation: Literal["self", "mention"]
    """`self` describes the result itself.

    `mention` is something the result references.
    """

    type: Literal["person"]
    """Always `person`."""

    id: Optional[str] = None
    """Stable ID of the record.

    Always present for `self`; missing for mentions that couldn't be matched.
    """

    description: Optional[str] = None
    """What the person does."""

    is_founder: Optional[bool] = None
    """Whether the person is currently a founder or co-founder. `null` when unknown."""

    location: Optional[ResultEntitySearchPersonEntityLocation] = None
    """Where the person lives."""

    match: Optional[ResultEntitySearchPersonEntityMatch] = None
    """How well the person matches the query. Returned only in `ultra` mode."""

    profiles: Optional[List[str]] = None
    """Public profile URLs.

    Send one to `POST /people/enrich` as `social_urls` for the full profile.
    """

    role: Optional[ResultEntitySearchPersonEntityRole] = None
    """The person's current role."""

    schools: Optional[List[str]] = None
    """Schools attended."""

    skills: Optional[List[str]] = None
    """Professional skills."""

    years_of_experience: Optional[int] = None
    """Years of professional experience. `null` when unknown."""


class ResultEntitySearchPaperEntity(BaseModel):
    """A research paper, with any details available."""

    relation: Literal["self", "mention"]
    """`self` describes the result itself.

    `mention` is something the result references.
    """

    title: str
    """Title of the paper."""

    type: Literal["paper"]
    """Always `paper`."""

    id: Optional[str] = None
    """Stable ID of the record.

    Always present for `self`; missing for mentions that couldn't be matched.
    """

    full_text_format: Optional[Literal["pdf", "html", "jats"]] = None
    """Format of the full text at `full_text_url`. `jats` is JATS XML."""

    full_text_url: Optional[str] = None
    """Direct URL of the full text."""

    published_at: Optional[datetime] = None
    """When the paper was published. `null` when unknown."""

    snippet: Optional[str] = None
    """
    Passage that matches your query, or the opening passage when you send only a
    paper ID.
    """

    url: Optional[str] = None
    """URL of the paper's landing page."""


ResultEntity: TypeAlias = Annotated[
    Union[ResultEntitySearchCompanyEntity, ResultEntitySearchPersonEntity, ResultEntitySearchPaperEntity],
    PropertyInfo(discriminator="type"),
]


class Result(BaseModel):
    description: str
    """Short summary of the result."""

    entities: List[ResultEntity]
    """
    Company, person, and paper details: for the result itself (`self`) or anything
    it references (`mention`). `null` means unknown. Skip types you don't recognize.
    """

    published_at: Optional[datetime] = None
    """Publish date, in ISO 8601. `null` when unknown."""

    title: str
    """Page title, headline, paper title, person's name, or company name."""

    url: str
    """Link to the page, article, paper, LinkedIn profile, or company website."""

    highlights: Optional[List[str]] = None
    """Passages of the result that best match your query.

    Returned when you send `highlights`.
    """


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


class Swarm(BaseModel):
    id: str
    """Share this ID across agents in the same organization.

    Use a new ID for each research run.
    """

    duplicates_skipped: int

    exhausted: bool
    """No remaining candidates in this retrieval window and no next page."""


class SearchResponse(BaseModel):
    next_cursor: Optional[str] = None
    """Pass as `cursor` to fetch the next page.

    `null` on the last page, and always on `web`.
    """

    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    results: List[Result]
    """Results, best match first."""

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""

    swarm: Optional[Swarm] = None
