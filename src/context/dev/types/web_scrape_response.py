# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "WebScrapeResponse",
    "Bytes",
    "BytesData",
    "CacheMetadata",
    "Changes",
    "ChangesData",
    "ChangesDataChecks",
    "Highlights",
    "HTML",
    "Images",
    "ImagesData",
    "Json",
    "Markdown",
    "Metadata",
    "MetadataAlternate",
    "MetadataHeading",
    "Network",
    "NetworkData",
    "Parsed",
    "Product",
    "ProductData",
    "ProductDataProduct",
    "ProductDataProductVariant",
    "Profile",
    "Screenshot",
    "ActionsApplied",
    "KeyMetadata",
]


class BytesData(BaseModel):
    base64: str
    """Response body as base64, after HTTP decompression. Up to 50 MiB decoded."""

    content_type: str = FieldInfo(alias="contentType")
    """`Content-Type` of the response."""


class Bytes(BaseModel):
    """The original response body, untouched by waits, actions, and filters."""

    data: Optional[BytesData] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class CacheMetadata(BaseModel):
    """Cache status of this response."""

    age_ms: int
    """Age of the cached data, in milliseconds. `0` for `miss` and `zdr`."""

    status: Literal["hit", "miss", "zdr"]
    """
    `hit` when served from cache, `miss` when fetched fresh, `zdr` when zero data
    retention bypassed the cache.
    """


class ChangesDataChecks(BaseModel):
    """Each check on its own, whether or not `changesParams.compareBy` used it."""

    content: Optional[Literal["changed", "unchanged"]] = None
    """Whether the page content changed since your last scrape.

    `null` when `status` is `new`.
    """

    etag: Optional[Literal["changed", "unchanged"]] = None
    """Whether the page's `ETag` header changed since your last scrape.

    `null` when either scrape had none.
    """


class ChangesData(BaseModel):
    """How the page compares with your last scrape of it."""

    checks: ChangesDataChecks
    """Each check on its own, whether or not `changesParams.compareBy` used it."""

    content_hash: str = FieldInfo(alias="contentHash")
    """Fingerprint of the page content. The same value means the same content."""

    diff: Optional[str] = None
    """Lines added (`+`) and removed (`-`) since your last scrape.

    Needs `changesParams.diff`. `null` when nothing changed, or above 400 changed
    lines or 200,000 characters.
    """

    previous_scrape_at: Optional[datetime] = FieldInfo(alias="previousScrapeAt", default=None)
    """When you last scraped this page. `null` when `status` is `new`."""

    status: Literal["new", "changed", "unchanged"]
    """
    `new` on your first scrape of this page with these content options, `changed`
    when it differs from your last scrape, `unchanged` otherwise.
    """


class Changes(BaseModel):
    """
    Whether the page's content changed since your last scrape with the same content options. If the page appears incomplete, `changes` can fail with `INCOMPLETE_CONTENT` even when Markdown succeeds. The previous baseline is preserved. Retry the scrape.
    """

    data: Optional[ChangesData] = None
    """How the page compares with your last scrape of it."""

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class Highlights(BaseModel):
    """Excerpts that best match your query, in page order.

    `[Heading]` adds context; `…` marks skipped text.
    """

    data: Optional[List[str]] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class HTML(BaseModel):
    """Rendered HTML of the page, after content filters."""

    data: Optional[str] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class ImagesData(BaseModel):
    alt: Optional[str] = None
    """Alt text. `null` when the image has none."""

    url: str
    """Image URL, or a data URI for inline images."""

    classification: Optional[
        Literal["photography", "illustration", "logo", "wordmark", "icon", "pattern", "graphic", "other"]
    ] = None
    """What the image shows, such as a photo, logo, or icon.

    Requires `classification` enrichment.
    """

    file_url: Optional[str] = FieldInfo(alias="fileUrl", default=None)
    """Hosted copy of the image, valid for 24 hours after capture.

    Requires `file` enrichment; not returned with ZDR.
    """

    height: Optional[int] = None
    """Image height in pixels. Requires `dimensions` enrichment."""

    width: Optional[int] = None
    """Image width in pixels. Requires `dimensions` enrichment."""


class Images(BaseModel):
    """Images found on the page, after content filters. `[]` when there are none."""

    data: Optional[List[ImagesData]] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class Json(BaseModel):
    """Object matching `jsonParams.schema`."""

    data: Optional[Dict[str, object]] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    is_truncated: Optional[Literal[True]] = FieldInfo(alias="isTruncated", default=None)
    """
    `true` when the page was too long to read in full, so some values may be
    missing.
    """

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class Markdown(BaseModel):
    """Page content as Markdown, after content filters."""

    data: Optional[str] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""

    source: Optional[Literal["markdown-direct", "html-conversion"]] = None
    """
    Where the Markdown came from: `markdown-direct` (published by the site) or
    `html-conversion` (converted from the page). Omitted for PDFs and other files.
    """


class MetadataAlternate(BaseModel):
    href: str
    """Absolute URL of the alternate version."""

    hreflang: Optional[str] = None
    """Language or locale of the alternate version, when present."""

    title: Optional[str] = None
    """Title of the alternate version, when present."""

    type: Optional[str] = None
    """MIME type of the alternate version, when present."""


class MetadataHeading(BaseModel):
    level: int
    """Heading level, from 1 (`h1`) to 6 (`h6`)."""

    text: str
    """Heading text with whitespace collapsed, truncated to 1000 characters."""


class Metadata(BaseModel):
    """Page metadata. Fields are omitted when not found."""

    additional_meta: Optional[Dict[str, Union[str, List[str]]]] = FieldInfo(alias="additionalMeta", default=None)
    """Other meta tags that don't have their own field."""

    alternates: Optional[List[MetadataAlternate]] = None
    """Alternate links from `link rel="alternate"` tags, as absolute URLs."""

    author: Optional[str] = None
    """Author, when present."""

    canonical_url: Optional[str] = FieldInfo(alias="canonicalUrl", default=None)
    """Absolute canonical URL, when present."""

    description: Optional[str] = None
    """Best description found on the page."""

    favicon: Optional[str] = None
    """Absolute favicon URL, when present."""

    headings: Optional[List[MetadataHeading]] = None
    """Headings (`h1` to `h6`) in page order, before any filtering. Up to 500."""

    image: Optional[str] = None
    """Main preview image URL."""

    json_ld: Optional[List[Dict[str, object]]] = FieldInfo(alias="jsonLd", default=None)
    """JSON-LD structured data blocks parsed from the page."""

    keywords: Optional[List[str]] = None
    """Keywords from the page's `keywords` meta tag."""

    language: Optional[str] = None
    """Page language, from the `html` `lang` attribute or language meta tags."""

    modified_time: Optional[str] = FieldInfo(alias="modifiedTime", default=None)
    """When the page was last modified, when present."""

    open_graph: Optional[Dict[str, Union[str, List[str]]]] = FieldInfo(alias="openGraph", default=None)
    """Open Graph tags, with the `og:` prefix removed and keys in camelCase."""

    published_time: Optional[str] = FieldInfo(alias="publishedTime", default=None)
    """When the page was published, when present."""

    robots: Optional[str] = None
    """`robots` meta directive, when present."""

    site_name: Optional[str] = FieldInfo(alias="siteName", default=None)
    """Name of the site or app."""

    title: Optional[str] = None
    """Best title found on the page."""

    twitter: Optional[Dict[str, Union[str, List[str]]]] = None
    """Twitter card tags, with the `twitter:` prefix removed and keys in camelCase."""


class NetworkData(BaseModel):
    body: str
    """Response body after HTTP decompression, as text or base64 per `encoding`."""

    encoding: Literal["utf8", "base64"]
    """`utf8` for text, JSON, XML, and HTML bodies; `base64` for others."""

    status: int
    """HTTP status code."""

    url: str
    """URL of the request."""

    content_type: Optional[str] = FieldInfo(alias="contentType", default=None)
    """`Content-Type` of the response. Absent when the response has none."""


class Network(BaseModel):
    """
    Responses the page loaded from URLs matching `networkParams.urls`, in arrival order. Up to 20, 2 MiB each.
    """

    data: Optional[List[NetworkData]] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class Parsed(BaseModel):
    """Fields extracted by `parseParams`.

    Custom rules return each field after content filters, with `null` when nothing matches (`[]` for `list` rules). Prebuilt parsers return the record or lists described under `parseParams.parser`.
    """

    data: Optional[Dict[str, object]] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    type: Literal[
        "custom",
        "google-maps",
        "google-maps-reviews",
        "google-play",
        "google-play-reviews",
        "app-store",
        "app-store-reviews",
        "g2-reviews",
        "instagram-profile",
        "instagram-post",
        "instagram-feed",
        "tiktok-profile",
        "tiktok-video",
        "tiktok-feed",
        "tiktok-comments",
        "tiktok-followers",
        "tiktok-following",
        "tiktok-user-search",
        "reddit-post",
        "reddit-search",
        "reddit-subreddit",
        "reddit-user",
        "yelp-search",
        "yelp-reviews",
        "tripadvisor-reviews",
        "amazon-search",
        "amazon-product",
        "amazon-pricing",
        "amazon-bestsellers",
        "amazon-seller",
        "amazon-reviews",
        "poshmark-listing",
        "poshmark-search",
        "shopgoodwill-item",
        "shopgoodwill-search",
        "goat-product",
        "goat-search",
        "stockx-product",
        "stockx-search",
        "farfetch-product",
        "farfetch-search",
        "ebay-listing",
        "ebay-search",
        "emails",
        "phone-numbers",
        "links",
    ]
    """
    Prebuilt parser that ran, or `custom` for custom rules or when `parse` was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class ProductDataProductVariant(BaseModel):
    attributes: Dict[str, str]
    """What sets this variant apart, such as color, size, material, or pattern."""

    images: List[str]
    """Image URLs for this variant."""

    sku: Optional[str] = None
    """SKU of this variant. `null` when not stated."""

    url: Optional[str] = None
    """URL of this variant, when available. Variants can share a URL."""

    availability: Optional[
        Literal[
            "in_stock", "out_of_stock", "limited_availability", "preorder", "backorder", "made_to_order", "discontinued"
        ]
    ] = None
    """Stock or ordering availability of this variant."""

    currency: Optional[str] = None
    """Currency code of `price`, such as `USD` or `EUR`, when stated."""

    price: Optional[float] = None
    """Price of this variant, when stated."""


class ProductDataProduct(BaseModel):
    """The extracted product. `null` when the page is not a product detail page."""

    availability: Optional[
        Literal[
            "in_stock", "out_of_stock", "limited_availability", "preorder", "backorder", "made_to_order", "discontinued"
        ]
    ] = None
    """Stock or ordering availability."""

    brand: Optional[str] = None
    """Brand or vendor."""

    category: Optional[str] = None
    """Product category."""

    currency: Optional[str] = None
    """ISO 4217 currency code of `price`."""

    description: Optional[str] = None
    """Product description."""

    dimensions: List[str]
    """Product dimensions as shown on the page."""

    features: List[str]
    """Key features and specifications."""

    images: List[str]
    """Product image URLs, main image first."""

    image_url: Optional[str] = FieldInfo(alias="imageUrl", default=None)
    """Main product image URL."""

    name: str
    """Product name."""

    price: Optional[float] = None
    """Current price."""

    regular_price: Optional[float] = FieldInfo(alias="regularPrice", default=None)
    """List price before any discount."""

    sku: Optional[str] = None
    """Product identifier such as a SKU or model number."""

    tags: List[str]
    """Product tags."""

    target_audience: List[str] = FieldInfo(alias="targetAudience")
    """Intended audience."""

    variants: List[ProductDataProductVariant]
    """Product variants, such as colors or sizes.

    May not include every variant the store offers.
    """


class ProductData(BaseModel):
    is_product_page: bool = FieldInfo(alias="isProductPage")
    """Whether the page is a product detail page."""

    product: Optional[ProductDataProduct] = None
    """The extracted product. `null` when the page is not a product detail page."""


class Product(BaseModel):
    """Product details found on the page."""

    data: Optional[ProductData] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class Profile(BaseModel):
    """Browser profile used for this scrape. `null` when no profile was requested."""

    id: str
    """ID of the browser profile.

    Save it, then pass it as `sharedParams.profile.profileId` to scrape as this user
    again.
    """


class Screenshot(BaseModel):
    """Screenshot as a base64 image data URL."""

    data: Optional[str] = None

    requested: bool
    """Whether you requested this output in `formats`."""

    success: Optional[bool] = None
    """
    `true` when the output succeeded, `false` when it failed, `null` when it was not
    requested.
    """

    error_code: Optional[str] = None
    """Machine-readable error code. Present only when `success` is `false`."""

    message: Optional[str] = None
    """Human-readable explanation of the error and how to resolve it."""


class ActionsApplied(BaseModel):
    instruction: str

    status: Literal["applied", "failed", "skipped"]
    """
    `applied` when the result was confirmed on the page, `failed` when it wasn't,
    and `skipped` when the action never ran.
    """

    completion_evidence: Optional[str] = FieldInfo(alias="completionEvidence", default=None)
    """What on the page confirmed the action worked."""

    duration_ms: Optional[float] = FieldInfo(alias="durationMs", default=None)

    error: Optional[str] = None

    method: Optional[str] = None

    target_description: Optional[str] = FieldInfo(alias="targetDescription", default=None)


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


class WebScrapeResponse(BaseModel):
    bytes: Bytes
    """The original response body, untouched by waits, actions, and filters."""

    cache_metadata: CacheMetadata
    """Cache status of this response."""

    changes: Changes
    """
    Whether the page's content changed since your last scrape with the same content
    options. If the page appears incomplete, `changes` can fail with
    `INCOMPLETE_CONTENT` even when Markdown succeeds. The previous baseline is
    preserved. Retry the scrape.
    """

    highlights: Highlights
    """Excerpts that best match your query, in page order.

    `[Heading]` adds context; `…` marks skipped text.
    """

    html: HTML
    """Rendered HTML of the page, after content filters."""

    images: Images
    """Images found on the page, after content filters. `[]` when there are none."""

    json_: Json = FieldInfo(alias="json")
    """Object matching `jsonParams.schema`."""

    markdown: Markdown
    """Page content as Markdown, after content filters."""

    metadata: Metadata
    """Page metadata. Fields are omitted when not found."""

    network: Network
    """
    Responses the page loaded from URLs matching `networkParams.urls`, in arrival
    order. Up to 20, 2 MiB each.
    """

    parsed: Parsed
    """Fields extracted by `parseParams`.

    Custom rules return each field after content filters, with `null` when nothing
    matches (`[]` for `list` rules). Prebuilt parsers return the record or lists
    described under `parseParams.parser`.
    """

    product: Product
    """Product details found on the page."""

    profile: Optional[Profile] = None
    """Browser profile used for this scrape. `null` when no profile was requested."""

    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    screenshot: Screenshot
    """Screenshot as a base64 image data URL."""

    url: str
    """
    Final URL after redirects and browser actions, or the last one reached when the
    site blocks the request.
    """

    actions_applied: Optional[List[ActionsApplied]] = FieldInfo(alias="actionsApplied", default=None)
    """One outcome per browser action, in order.

    If the browser reports a failed or skipped step, synchronous POST /v1/web/scrape
    returns any available HTML or screenshot you requested. Check `actionsApplied`
    before using the capture. Delivering one or both captures incurs a single
    2-credit base charge. Normal burst pricing and exemptions apply. Failed
    extractions cost nothing. Other requested outputs report `ACTION_FAILED` unless
    the page was missing or the request timed out. Without a capture, the same
    charge applies if any step failed and a `perform` step was applied or failed. On
    timeout, the same charge applies if a `perform` step was applied or failed, or a
    browser request containing one was still in flight. A reply without action
    outcomes does not count. If the browser reports a page or action failure and no
    attempt captures the page, the same charge applies when the API cancels another
    attempt containing a `perform`, even before that step starts. Normal 404 billing
    still applies.
    """

    is_partial: Optional[Literal[True]] = FieldInfo(alias="isPartial", default=None)
    """`true` when at least one output succeeded and the request was incomplete.

    This includes a capture returned after a failed or skipped action, even if all
    requested formats succeeded. Absent otherwise.
    """

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""
