# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from pydantic import Field as FieldInfo

from .._utils import PropertyInfo
from .._models import BaseModel
from .retry_config import RetryConfig

__all__ = [
    "MonitorListResponse",
    "Data",
    "DataChangeDetection",
    "DataChangeDetectionMonitorsExactChangeDetection",
    "DataChangeDetectionMonitorsSemanticChangeDetection",
    "DataSchedule",
    "DataTarget",
    "DataTargetMonitorsPageTarget",
    "DataTargetMonitorsPageTargetAction",
    "DataTargetMonitorsPageTargetActionWebScrapeWaitAction",
    "DataTargetMonitorsPageTargetActionWebScrapePerformAction",
    "DataTargetMonitorsPageTargetActionWebScrapeScrollAction",
    "DataTargetMonitorsSitemapTarget",
    "DataTargetMonitorsExtractTarget",
    "DataTargetMonitorsSearchTarget",
    "DataBaseline",
    "DataBaselineMonitorsPageBaseline",
    "DataBaselineMonitorsSitemapBaseline",
    "DataBaselineMonitorsExtractBaseline",
    "DataBaselineMonitorsSearchBaseline",
    "DataBaselineMonitorsSearchBaselineResult",
    "DataLastError",
    "DataWebhook",
    "DataWebhookFailure",
    "KeyMetadata",
]


class DataChangeDetectionMonitorsExactChangeDetection(BaseModel):
    """
    Report every change: text on pages, URLs in sitemaps, and new results for searches.
    """

    type: Literal["exact"]
    """Use `exact` to compare visible text, sitemap URLs, or search results."""


class DataChangeDetectionMonitorsSemanticChangeDetection(BaseModel):
    """
    Report only the changes that matter, judged against your `instructions` and `schema`.
    """

    type: Literal["semantic"]
    """Use `semantic` to report only changes that match the target's `instructions`."""

    confidence_threshold: Optional[float] = None
    """Minimum confidence a change needs to be reported.

    Raise it for fewer, more certain alerts.
    """


DataChangeDetection: TypeAlias = Annotated[
    Union[DataChangeDetectionMonitorsExactChangeDetection, DataChangeDetectionMonitorsSemanticChangeDetection],
    PropertyInfo(discriminator="type"),
]


class DataSchedule(BaseModel):
    """Run at a fixed interval, anywhere from every 10 minutes to once a year."""

    frequency: int
    """Number of `unit`s between runs, such as `6` with `hours`.

    The total must be between 10 minutes and 1 year.
    """

    type: Literal["interval"]
    """Use `interval` to run on a repeating schedule."""

    unit: Literal["minutes", "hours", "days"]
    """Time unit for `frequency`."""


class DataTargetMonitorsPageTargetActionWebScrapeWaitAction(BaseModel):
    """Pause for a fixed time before the next action."""

    do: Literal["wait"]
    """Use `wait` to pause for a fixed duration."""

    time_ms: int = FieldInfo(alias="timeMs")
    """Time to pause in milliseconds before the next action."""


class DataTargetMonitorsPageTargetActionWebScrapePerformAction(BaseModel):
    """Perform one browser instruction written in plain language."""

    action: str
    """One browser instruction, such as clicking a button or entering text."""

    do: Literal["perform"]
    """Use `perform` for a plain-language browser instruction."""


class DataTargetMonitorsPageTargetActionWebScrapeScrollAction(BaseModel):
    """Scroll the page or a container, waiting for new content after each scroll."""

    do: Literal["scroll"]
    """Use `scroll` to move through the page or a container."""

    amount: Union[int, Literal["viewport", "max"], None] = None
    """Distance per scroll: pixels, one `viewport`, or `max` to reach the end."""

    container: Optional[str] = None
    """Scroll the first container matching this CSS selector. Omit to scroll the page."""

    direction: Optional[Literal["up", "down", "left", "right"]] = None
    """Direction to scroll."""

    max_scrolls: Optional[int] = FieldInfo(alias="maxScrolls", default=None)
    """Maximum number of scroll steps. Stops early when the page stops changing."""


DataTargetMonitorsPageTargetAction: TypeAlias = Annotated[
    Union[
        DataTargetMonitorsPageTargetActionWebScrapeWaitAction,
        DataTargetMonitorsPageTargetActionWebScrapePerformAction,
        DataTargetMonitorsPageTargetActionWebScrapeScrollAction,
    ],
    PropertyInfo(discriminator="do"),
]


class DataTargetMonitorsPageTarget(BaseModel):
    """Watch one web page.

    `exact` reports any text change; `semantic` reports only changes that match your `instructions`.
    """

    type: Literal["page"]
    """Use `page` to watch one web page."""

    url: str
    """Public HTTP(S) URL of the page to watch."""

    actions: Optional[List[DataTargetMonitorsPageTargetAction]] = None
    """Browser actions to run, in order, before each check.

    Requires pay as you go or a subscription. Changing it resets the baseline.
    """

    exclude_selectors: Optional[List[str]] = None
    """CSS selectors for the parts of the page to ignore.

    Changing it resets the baseline.
    """

    include_selectors: Optional[List[str]] = None
    """CSS selectors for the parts of the page to watch.

    Defaults to the main content. Changing it resets the baseline.
    """

    instructions: Optional[str] = None
    """Describe the changes you care about, in plain language.

    Uses `semantic` detection.
    """

    normalize_whitespace: Optional[bool] = None
    """Ignore edits that only change spacing."""


class DataTargetMonitorsSitemapTarget(BaseModel):
    """Watch a sitemap and report URLs that are added or removed."""

    type: Literal["sitemap"]
    """Use `sitemap` to watch a site for added or removed URLs."""

    url: str
    """Public HTTP(S) URL of the sitemap to watch."""

    exclude: Optional[List[str]] = None
    """Path patterns of URLs to ignore, such as `/legal/*`."""

    include: Optional[List[str]] = None
    """Path patterns of URLs to track, such as `/blog/*`."""

    max_urls: Optional[int] = None
    """Maximum number of URLs to track."""


class DataTargetMonitorsExtractTarget(BaseModel):
    """Watch structured data across a site and get alerted to meaningful changes.

    Pages are picked from your `schema` and `instructions` and refreshed over time.
    """

    instructions: str
    """Describe the facts to track and the changes to report, in plain language."""

    type: Literal["extract"]
    """Use `extract` to watch structured data across selected pages."""

    url: str
    """Public HTTP(S) URL where page discovery starts, usually the home page."""

    follow_subdomains: Optional[bool] = None
    """Also discover pages on subdomains of the site."""

    max_depth: Optional[int] = None
    """Maximum link depth from `url`. `0` tracks only the starting page."""

    max_pages: Optional[int] = None
    """Maximum number of pages to track."""

    schema_: Optional[Dict[str, object]] = FieldInfo(alias="schema", default=None)
    """JSON Schema for the data to extract, up to 20,000 characters.

    Also guides which pages are tracked. Defaults to a `summary` and a `key_points`
    list.
    """


class DataTargetMonitorsSearchTarget(BaseModel):
    """Search the web on every run and report new results.

    `semantic` reports only new developments that match your `instructions`; `exact` reports every new result.
    """

    query: str
    """Web search query to run on every check.

    Supports `site:`, `-site:`, and quoted phrases.
    """

    type: Literal["search"]
    """Use `search` to watch the web for new results about a topic."""

    instructions: Optional[str] = None
    """Describe the new results that matter, in plain language.

    Defaults to `query`. Can't be used with `exact` detection.
    """


DataTarget: TypeAlias = Annotated[
    Union[
        DataTargetMonitorsPageTarget,
        DataTargetMonitorsSitemapTarget,
        DataTargetMonitorsExtractTarget,
        DataTargetMonitorsSearchTarget,
    ],
    PropertyInfo(discriminator="type"),
]


class DataBaselineMonitorsPageBaseline(BaseModel):
    """The page's visible text from the last capture."""

    captured_at: datetime
    """When the baseline was last captured or updated."""

    text: str
    """Visible page text from the last capture."""


class DataBaselineMonitorsSitemapBaseline(BaseModel):
    """The sitemap's URLs from the last capture."""

    captured_at: datetime
    """When the baseline was last captured or updated."""

    url_count: int
    """Number of URLs in the baseline."""

    urls: List[str]
    """Normalized sitemap URLs from the last capture, sorted."""


class DataBaselineMonitorsExtractBaseline(BaseModel):
    """The pages being tracked and the data last extracted from them."""

    captured_at: datetime
    """When `data` was last extracted."""

    data: object
    """Latest extracted data, in the shape of your `schema`.

    Refreshed at most once a day. `null` before the first capture.
    """

    urls_analyzed: List[str]
    """Pages the monitor tracks for changes."""


class DataBaselineMonitorsSearchBaselineResult(BaseModel):
    description: str
    """Result snippet."""

    published_at: Optional[datetime] = None
    """When the result was published. `null` when unknown."""

    title: str
    """Title of the result."""

    url: str
    """URL of the result."""


class DataBaselineMonitorsSearchBaseline(BaseModel):
    """The search results from the last capture."""

    captured_at: datetime
    """When the baseline was last captured or updated."""

    results: List[DataBaselineMonitorsSearchBaselineResult]
    """Search results from the last capture."""


DataBaseline: TypeAlias = Union[
    DataBaselineMonitorsPageBaseline,
    DataBaselineMonitorsSitemapBaseline,
    DataBaselineMonitorsExtractBaseline,
    DataBaselineMonitorsSearchBaseline,
    None,
]


class DataLastError(BaseModel):
    """Error from the most recent failed run. `null` when the last run succeeded."""

    code: str
    """Machine-readable error code, such as `fetch_failed`."""

    message: str
    """Human-readable explanation of the error."""


class DataWebhook(BaseModel):
    """Webhook that receives monitor events. `null` when no webhook is configured."""

    url: str
    """Public HTTP(S) URL that receives events.

    Slack and GovSlack webhook URLs get formatted messages.
    """

    events: Optional[List[Literal["change.detected", "run.completed"]]] = None
    """Events to send.

    Defaults to `change.detected`. Add `run.completed` to hear about every completed
    run, even when nothing changed.
    """

    retry: Optional[RetryConfig] = None
    """Automatic retry settings. Pass `{}` for the default schedule."""

    secret: Optional[str] = None
    """Secret for verifying deliveries.

    Returned only to API keys with full access or the `monitors:write` permission.
    """


class DataWebhookFailure(BaseModel):
    """Details when webhook deliveries are failing.

    `null` when they succeed or no webhook is set.
    """

    consecutive_failures: int
    """Number of failed delivery attempts in a row."""

    last_failed_at: datetime
    """When the most recent delivery failed."""

    last_message: str
    """Human-readable explanation of the most recent failure."""

    last_status: Literal["rejected", "failed", "skipped_unsafe_url"]
    """
    How the last failed delivery ended: `rejected` (non-2xx response), `failed` (no
    response), or `skipped_unsafe_url` (the URL isn't a safe public endpoint).
    """


class Data(BaseModel):
    """
    Watches a page, sitemap, site data, or search on a schedule and records every change it detects.
    """

    id: str
    """Unique ID of the monitor."""

    change_detection: DataChangeDetection
    """How changes are judged.

    Defaults to `semantic` for extract targets, search targets, and pages with
    `instructions`; otherwise `exact`. Sitemaps support only `exact`, and extract
    targets only `semantic`.
    """

    created_at: datetime
    """When the monitor was created."""

    mode: Literal["web"]
    """Monitor category. Always `web`."""

    name: str
    """Display name of the monitor."""

    schedule: DataSchedule
    """Run at a fixed interval, anywhere from every 10 minutes to once a year."""

    status: Literal["active", "paused", "failed"]
    """`active` runs on schedule.

    `failed` keeps running and returns to `active` on the next success. `paused`
    waits until you set it to `active`; repeated failures or low credits also pause
    a monitor.
    """

    target: DataTarget
    """
    What to watch: a page, a sitemap, data extracted from a site, or web search
    results.
    """

    updated_at: datetime
    """When the monitor was last updated."""

    baseline: Optional[DataBaseline] = None
    """What the next run compares against.

    Returned only by `GET /monitors/{monitor_id}`. `null` until the first capture,
    or after the target changes.
    """

    last_change_at: Optional[datetime] = None
    """When the monitor last detected a change. `null` until it detects one."""

    last_error: Optional[DataLastError] = None
    """Error from the most recent failed run. `null` when the last run succeeded."""

    last_run_at: Optional[datetime] = None
    """When the most recent run ended. `null` until the first run ends."""

    next_run_at: Optional[datetime] = None
    """When the next scheduled run is due. `null` while paused."""

    policies: Optional[List[str]] = None
    """Access policy IDs applied to every run."""

    tags: Optional[List[str]] = None
    """Labels for grouping monitors.

    Filter monitors, changes, and credit usage by tag.
    """

    webhook: Optional[DataWebhook] = None
    """Webhook that receives monitor events. `null` when no webhook is configured."""

    webhook_failure: Optional[DataWebhookFailure] = None
    """Details when webhook deliveries are failing.

    `null` when they succeed or no webhook is set.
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


class MonitorListResponse(BaseModel):
    data: List[Data]
    """Monitors on this page."""

    has_more: bool
    """Whether more results are available after this page."""

    next_cursor: Optional[str] = None
    """Pass as `cursor` to fetch the next page. `null` on the last page."""

    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""
