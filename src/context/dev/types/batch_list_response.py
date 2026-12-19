# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .intake import Intake
from .failure import Failure
from .._models import BaseModel
from .crawl_controls import CrawlControls
from .page_error_count import PageErrorCount

__all__ = [
    "BatchListResponse",
    "Data",
    "DataCredits",
    "DataFormats",
    "DataProgress",
    "DataResults",
    "DataResultsFile",
    "DataTiming",
    "KeyMetadata",
]


class DataCredits(BaseModel):
    """Credits reserved, refunded, and charged for the batch."""

    net: int
    """`reserved` minus `refunded` plus `ocr_charged`."""

    ocr_charged: int
    """Credits charged for OCR when the batch finishes."""

    refunded: int
    """Credits returned when the batch finishes, such as for failed or skipped pages."""

    reserved: int
    """Credits reserved before scraping starts. `0` while `pending`."""


class DataFormats(BaseModel):
    """Formats requested for each page, as submitted in `input.data.formats`."""

    bytes: Optional[bool] = None
    """Return the original file or response body, untouched."""

    changes: Optional[bool] = None
    """Report whether the page changed since your last scrape.

    Always reads the live page, so `maxAgeMs` is ignored. Not available with ZDR.
    """

    highlights: Optional[bool] = None
    """Return Markdown excerpts relevant to `highlightsParams.query`."""

    html: Optional[bool] = None
    """Return the rendered HTML."""

    images: Optional[bool] = None
    """Return the images found on the page."""

    json_: Optional[bool] = FieldInfo(alias="json", default=None)
    """Return structured data that matches your own schema (`jsonParams.schema`)."""

    markdown: Optional[bool] = None
    """Return clean Markdown of the page, or a video's transcript."""

    network: Optional[bool] = None
    """
    Return the API responses a page loads, such as the JSON behind prices, from URLs
    matching `networkParams.urls`. Raise `sharedParams.waitFor` for late data. Adds
    1 credit and skips the cache.
    """

    parse: Optional[bool] = None
    """Return fields extracted with your CSS rules or a prebuilt parser, as `parsed`."""

    product: Optional[bool] = None
    """Return product details such as name, price, and availability."""

    screenshot: Optional[bool] = None
    """Return a screenshot of the page."""


class DataProgress(BaseModel):
    """Page counts so far. Check `status` to know when the batch is done."""

    failed: int
    """Pages that could not be scraped."""

    pending: int
    """Pages not attempted yet. A link-following crawl reports `0` once it finishes."""

    succeeded: int
    """Pages scraped successfully."""


class DataResultsFile(BaseModel):
    bytes: int
    """Compressed file size in bytes."""

    items: int
    """Number of result records in this file."""

    url: str
    """Temporary download URL for a gzipped NDJSON file of result records."""


class DataResults(BaseModel):
    """Links to download the results.

    `null` until the batch finishes. Files are deleted after 180 days.
    """

    expires_at: str
    """When these links expire, 24 hours after this response.

    Retrieve the batch again for fresh ones.
    """

    files: List[DataResultsFile]
    """Result files, in no particular order."""


class DataTiming(BaseModel):
    """When the batch was created, started, and finished."""

    completed_at: Optional[str] = None
    """When the batch reached a final status. `null` until then."""

    created_at: str
    """When the batch was created."""

    started_at: Optional[str] = None
    """When scraping started. `null` until the batch is `running`."""


class Data(BaseModel):
    """An asynchronous scrape or crawl job."""

    id: str
    """Unique ID of the batch."""

    crawl: Optional[CrawlControls] = None
    """Crawl settings as submitted."""

    credits: DataCredits
    """Credits reserved, refunded, and charged for the batch."""

    failure: Optional[Failure] = None
    """Why the whole batch failed. Single page failures are counted in `page_errors`."""

    formats: DataFormats
    """Formats requested for each page, as submitted in `input.data.formats`."""

    input: Intake
    """Page counts from your submission."""

    mode: Literal["scrape", "crawl"]
    """`scrape` for a URL list, `crawl` for a site crawl."""

    page_errors: List[PageErrorCount]
    """Page failures grouped by error code, most common first.

    For the batch itself failing, see `failure`.
    """

    progress: DataProgress
    """Page counts so far. Check `status` to know when the batch is done."""

    results: Optional[DataResults] = None
    """Links to download the results.

    `null` until the batch finishes. Files are deleted after 180 days.
    """

    status: Literal["pending", "queued", "running", "cancelling", "completed", "cancelled", "failed"]
    """
    `pending` is being validated or waiting for a slot, `queued` is ready to start,
    and `running` is scraping. `completed`, `cancelled`, and `failed` are final.
    """

    tags: List[str]
    """Tags set when the batch was submitted."""

    timing: DataTiming
    """When the batch was created, started, and finished."""

    policies: Optional[List[str]] = None
    """Access policy IDs applied to every page."""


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


class BatchListResponse(BaseModel):
    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    data: Optional[List[Data]] = None
    """Batches on this page."""

    has_more: Optional[bool] = None
    """Whether more results are available after this page."""

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""

    next_cursor: Optional[str] = None
    """Pass as `cursor` to fetch the next page. `null` on the last page."""
