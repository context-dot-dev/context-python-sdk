# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .storage_param import StorageParam
from .retry_config_param import RetryConfigParam

__all__ = [
    "BatchSubmitParams",
    "Input",
    "InputScrape",
    "InputScrapeData",
    "InputScrapeDataBatchUnifiedScrapeData",
    "InputScrapeDataBatchUnifiedScrapeDataFormats",
    "InputScrapeDataBatchUnifiedScrapeDataURL",
    "InputScrapeDataBatchUnifiedScrapeDataChangesParams",
    "InputScrapeDataBatchUnifiedScrapeDataHighlightsParams",
    "InputScrapeDataBatchUnifiedScrapeDataImageParams",
    "InputScrapeDataBatchUnifiedScrapeDataJsonParams",
    "InputScrapeDataBatchUnifiedScrapeDataMarkdownParams",
    "InputScrapeDataBatchUnifiedScrapeDataNetworkParams",
    "InputScrapeDataBatchUnifiedScrapeDataParseParams",
    "InputScrapeDataBatchUnifiedScrapeDataParseParamsCustomParser",
    "InputScrapeDataBatchUnifiedScrapeDataParseParamsCustomParserRules",
    "InputScrapeDataBatchUnifiedScrapeDataParseParamsCustomParserRulesUnionMember1",
    "InputScrapeDataBatchUnifiedScrapeDataParseParamsPrebuiltParser",
    "InputScrapeDataBatchUnifiedScrapeDataProductParams",
    "InputScrapeDataBatchUnifiedScrapeDataScreenshotParams",
    "InputScrapeDataBatchUnifiedScrapeDataScreenshotParamsArea",
    "InputScrapeDataBatchUnifiedScrapeDataScreenshotParamsAreaElement",
    "InputScrapeDataBatchUnifiedScrapeDataScreenshotParamsAreaRectangle",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParams",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsAction",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionPerform",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionScroll",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionWait",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionWaitFor",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsCustomProxy",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsParsers",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsParsersPdf",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsProfile",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsProfileExisting",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsProfileNew",
    "InputScrapeDataBatchUnifiedScrapeDataSharedParamsViewport",
    "InputScrapeDataBatchUnifiedScrapeDataTimeoutOpts",
    "InputScrapeDataMarkdown",
    "InputScrapeDataMarkdownURL",
    "InputScrapeDataMarkdownOptions",
    "InputScrapeDataMarkdownOptionsPdf",
    "InputScrapeDataHTML",
    "InputScrapeDataHtmlurL",
    "InputScrapeDataHTMLOptions",
    "InputScrapeDataHTMLOptionsPdf",
    "InputCrawl",
    "InputCrawlData",
    "InputCrawlDataBatchUnifiedCrawlData",
    "InputCrawlDataBatchUnifiedCrawlDataFormats",
    "InputCrawlDataBatchUnifiedCrawlDataSource",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURL",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControls",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsExclude",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsExcludeCrawlRegexMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsExcludeCrawlProductMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollow",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollowCrawlRegexMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollowCrawlPaginationMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollowCrawlProductMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsScrape",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsScrapeCrawlRegexMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsScrapeCrawlProductMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceSitemap",
    "InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControls",
    "InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsExclude",
    "InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsExcludeCrawlRegexMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsExcludeCrawlProductMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsScrape",
    "InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsScrapeCrawlRegexMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsScrapeCrawlProductMatcher",
    "InputCrawlDataBatchUnifiedCrawlDataChangesParams",
    "InputCrawlDataBatchUnifiedCrawlDataHighlightsParams",
    "InputCrawlDataBatchUnifiedCrawlDataImageParams",
    "InputCrawlDataBatchUnifiedCrawlDataJsonParams",
    "InputCrawlDataBatchUnifiedCrawlDataMarkdownParams",
    "InputCrawlDataBatchUnifiedCrawlDataNetworkParams",
    "InputCrawlDataBatchUnifiedCrawlDataParseParams",
    "InputCrawlDataBatchUnifiedCrawlDataParseParamsCustomParser",
    "InputCrawlDataBatchUnifiedCrawlDataParseParamsCustomParserRules",
    "InputCrawlDataBatchUnifiedCrawlDataParseParamsCustomParserRulesUnionMember1",
    "InputCrawlDataBatchUnifiedCrawlDataParseParamsPrebuiltParser",
    "InputCrawlDataBatchUnifiedCrawlDataProductParams",
    "InputCrawlDataBatchUnifiedCrawlDataScreenshotParams",
    "InputCrawlDataBatchUnifiedCrawlDataScreenshotParamsArea",
    "InputCrawlDataBatchUnifiedCrawlDataScreenshotParamsAreaElement",
    "InputCrawlDataBatchUnifiedCrawlDataScreenshotParamsAreaRectangle",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParams",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsAction",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionPerform",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionScroll",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionWait",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionWaitFor",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsCustomProxy",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsParsers",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsParsersPdf",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsProfile",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsProfileExisting",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsProfileNew",
    "InputCrawlDataBatchUnifiedCrawlDataSharedParamsViewport",
    "InputCrawlDataBatchUnifiedCrawlDataTimeoutOpts",
    "InputCrawlDataMarkdown",
    "InputCrawlDataMarkdownSource",
    "InputCrawlDataMarkdownSourceStartURL",
    "InputCrawlDataMarkdownSourceStartURLControls",
    "InputCrawlDataMarkdownSourceStartURLControlsExclude",
    "InputCrawlDataMarkdownSourceStartURLControlsExcludeCrawlRegexMatcher",
    "InputCrawlDataMarkdownSourceStartURLControlsExcludeCrawlProductMatcher",
    "InputCrawlDataMarkdownSourceStartURLControlsFollow",
    "InputCrawlDataMarkdownSourceStartURLControlsFollowCrawlRegexMatcher",
    "InputCrawlDataMarkdownSourceStartURLControlsFollowCrawlPaginationMatcher",
    "InputCrawlDataMarkdownSourceStartURLControlsFollowCrawlProductMatcher",
    "InputCrawlDataMarkdownSourceStartURLControlsScrape",
    "InputCrawlDataMarkdownSourceStartURLControlsScrapeCrawlRegexMatcher",
    "InputCrawlDataMarkdownSourceStartURLControlsScrapeCrawlProductMatcher",
    "InputCrawlDataMarkdownSourceSitemap",
    "InputCrawlDataMarkdownSourceSitemapControls",
    "InputCrawlDataMarkdownSourceSitemapControlsExclude",
    "InputCrawlDataMarkdownSourceSitemapControlsExcludeCrawlRegexMatcher",
    "InputCrawlDataMarkdownSourceSitemapControlsExcludeCrawlProductMatcher",
    "InputCrawlDataMarkdownSourceSitemapControlsScrape",
    "InputCrawlDataMarkdownSourceSitemapControlsScrapeCrawlRegexMatcher",
    "InputCrawlDataMarkdownSourceSitemapControlsScrapeCrawlProductMatcher",
    "InputCrawlDataMarkdownOptions",
    "InputCrawlDataMarkdownOptionsPdf",
    "InputCrawlDataHTML",
    "InputCrawlDataHTMLSource",
    "InputCrawlDataHTMLSourceStartURL",
    "InputCrawlDataHTMLSourceStartURLControls",
    "InputCrawlDataHTMLSourceStartURLControlsExclude",
    "InputCrawlDataHTMLSourceStartURLControlsExcludeCrawlRegexMatcher",
    "InputCrawlDataHTMLSourceStartURLControlsExcludeCrawlProductMatcher",
    "InputCrawlDataHTMLSourceStartURLControlsFollow",
    "InputCrawlDataHTMLSourceStartURLControlsFollowCrawlRegexMatcher",
    "InputCrawlDataHTMLSourceStartURLControlsFollowCrawlPaginationMatcher",
    "InputCrawlDataHTMLSourceStartURLControlsFollowCrawlProductMatcher",
    "InputCrawlDataHTMLSourceStartURLControlsScrape",
    "InputCrawlDataHTMLSourceStartURLControlsScrapeCrawlRegexMatcher",
    "InputCrawlDataHTMLSourceStartURLControlsScrapeCrawlProductMatcher",
    "InputCrawlDataHTMLSourceSitemap",
    "InputCrawlDataHTMLSourceSitemapControls",
    "InputCrawlDataHTMLSourceSitemapControlsExclude",
    "InputCrawlDataHTMLSourceSitemapControlsExcludeCrawlRegexMatcher",
    "InputCrawlDataHTMLSourceSitemapControlsExcludeCrawlProductMatcher",
    "InputCrawlDataHTMLSourceSitemapControlsScrape",
    "InputCrawlDataHTMLSourceSitemapControlsScrapeCrawlRegexMatcher",
    "InputCrawlDataHTMLSourceSitemapControlsScrapeCrawlProductMatcher",
    "InputCrawlDataHTMLOptions",
    "InputCrawlDataHTMLOptionsPdf",
    "Webhook",
]


class BatchSubmitParams(TypedDict, total=False):
    input: Required[Input]
    """What to scrape: a list of URLs (`scrape`) or a site crawl (`crawl`)."""

    policies: SequenceNotStr[str]
    """IDs of access policies to apply to every page.

    A URL must pass all of them. Access policies must be enabled for your
    organization.
    """

    storage: StorageParam
    """Amazon S3 destination for batch results.

    Allow the Context.dev delivery role to use `s3:PutObject` on the prefix only
    when `aws:PrincipalTag/organization_id` equals your Context.dev organization ID.
    Results remain available from `GET /batch/{batch_id}/results` even if an upload
    fails.
    """

    tags: SequenceNotStr[str]
    """Tags to store on the batch. Filter `GET /batch/list` by them later."""

    webhook: Webhook
    """Webhook to notify when the batch finishes.

    Pass `retry: {}` for automatic retries, or omit `retry` for a single attempt.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]
    """Unique key for this submission.

    Retrying with the same key and body returns the original batch instead of a new
    one.
    """


class InputScrapeDataBatchUnifiedScrapeDataFormats(TypedDict, total=False):
    """Outputs to return. Turn on as many as you need in one request."""

    bytes: bool
    """Return the original file or response body, untouched."""

    changes: bool
    """Report whether the page changed since your last scrape.

    Always reads the live page, so `maxAgeMs` is ignored. Not available with ZDR.
    """

    highlights: bool
    """Return Markdown excerpts relevant to `highlightsParams.query`."""

    html: bool
    """Return the rendered HTML."""

    images: bool
    """Return the images found on the page."""

    json: bool
    """Return structured data that matches your own schema (`jsonParams.schema`)."""

    markdown: bool
    """Return clean Markdown of the page, or a video's transcript."""

    network: bool
    """
    Return the API responses a page loads, such as the JSON behind prices, from URLs
    matching `networkParams.urls`. Raise `sharedParams.waitFor` for late data. Adds
    1 credit and skips the cache.
    """

    parse: bool
    """Return fields extracted with your CSS rules or a prebuilt parser, as `parsed`."""

    product: bool
    """Return product details such as name, price, and availability."""

    screenshot: bool
    """Return a screenshot of the page."""


class InputScrapeDataBatchUnifiedScrapeDataURL(TypedDict, total=False):
    """A page to scrape, with optional `itemId` and `meta` to match it to its result."""

    url: Required[str]
    """URL of the page."""

    item_id: Annotated[str, PropertyInfo(alias="itemId")]
    """Your ID for this page, returned with its result.

    The same URL can use different IDs.
    """

    meta: Dict[str, object]
    """Custom JSON returned unchanged with this page's result."""


class InputScrapeDataBatchUnifiedScrapeDataChangesParams(TypedDict, total=False):
    """Options for the `changes` output. Use with `formats.changes: true`."""

    compare_by: Annotated[List[Literal["content", "etag"]], PropertyInfo(alias="compareBy")]
    """
    What counts as a change: `content` compares the page content, `etag` compares
    its `ETag` header. Any one can trigger it. `etag` falls back to `content` when
    the page has none.
    """

    diff: bool
    """
    Also return the lines added and removed since your last scrape, as
    `changes.data.diff`.
    """

    stream_id: Annotated[str, PropertyInfo(alias="streamId")]
    """Name for a separate change history.

    Scrapes are compared only with others that use the same `streamId`.
    """


class InputScrapeDataBatchUnifiedScrapeDataHighlightsParams(TypedDict, total=False):
    """Query for the `highlights` output. Required with `formats.highlights: true`."""

    query: Required[str]
    """Question or topic to find relevant passages for."""

    max_characters: Annotated[int, PropertyInfo(alias="maxCharacters")]
    """Maximum combined length of the returned passages, in characters."""


class InputScrapeDataBatchUnifiedScrapeDataImageParams(TypedDict, total=False):
    """Options for the `images` output. Use with `formats.images: true`."""

    dedupe: Literal["none", "visual"]
    """`visual` drops duplicate images and keeps the largest copy."""

    enrich: List[Literal["dimensions", "classification", "file"]]
    """
    Extra details for each image: `dimensions` adds `width` and `height`,
    `classification` says what it shows, and `file` adds a hosted `fileUrl`.
    """


class InputScrapeDataBatchUnifiedScrapeDataJsonParams(TypedDict, total=False):
    """Schema and instructions for the `json` output.

    Required with `formats.json: true`.
    """

    schema: Required[Dict[str, object]]
    """JSON Schema for the object you want back, not an example.

    Must describe a top-level object, up to 50 KB. Make fields nullable when a page
    may not state them.
    """

    instructions: str
    """Extra guidance, such as which facts to prefer."""


class InputScrapeDataBatchUnifiedScrapeDataMarkdownParams(TypedDict, total=False):
    """Options for the `markdown` output. Use with `formats.markdown: true`."""

    include_images: Annotated[bool, PropertyInfo(alias="includeImages")]
    """Include image references in the Markdown (`html-conversion` only)."""

    include_links: Annotated[bool, PropertyInfo(alias="includeLinks")]
    """Keep link URLs in the Markdown (`html-conversion` only)."""

    inline_images: Annotated[Literal["placeholder", "preserve"], PropertyInfo(alias="inlineImages")]
    """
    How to write base64 images: `placeholder` shortens them, `preserve` keeps them
    in full. Needs `includeImages` (`html-conversion` only).
    """

    source_preference: Annotated[
        List[Literal["html-conversion", "markdown-direct"]], PropertyInfo(alias="sourcePreference")
    ]
    """Where to get the Markdown, in order of preference.

    `html-conversion` converts the page; `markdown-direct` uses Markdown the site
    publishes.
    """


class InputScrapeDataBatchUnifiedScrapeDataNetworkParams(TypedDict, total=False):
    """URL patterns for the `network` output. Required with `formats.network: true`."""

    urls: Required[SequenceNotStr[str]]
    """Full-URL patterns where `*` matches any characters."""


class InputScrapeDataBatchUnifiedScrapeDataParseParamsCustomParserRulesUnionMember1(TypedDict, total=False):
    selector: Required[str]
    """CSS selector to match within the current page or parent rule."""

    output: Union[Literal["text", "html"], str, object]
    """
    What to return: `text`, `html`, an attribute such as `@href`, or nested field
    rules. Defaults to `text`.
    """

    type: Literal["item", "list"]
    """Return the first match with `item` or all matches with `list`."""


InputScrapeDataBatchUnifiedScrapeDataParseParamsCustomParserRules: TypeAlias = Union[
    str, InputScrapeDataBatchUnifiedScrapeDataParseParamsCustomParserRulesUnionMember1
]


class InputScrapeDataBatchUnifiedScrapeDataParseParamsCustomParser(TypedDict, total=False):
    rules: Required[Dict[str, InputScrapeDataBatchUnifiedScrapeDataParseParamsCustomParserRules]]
    """
    Output field names mapped to a CSS selector, such as `h1` or `a@href`, or a rule
    object. Up to 100 fields, nested up to 5 levels.
    """

    type: Literal["custom"]
    """Extract fields with custom CSS rules. The default when `type` is omitted."""


class InputScrapeDataBatchUnifiedScrapeDataParseParamsPrebuiltParser(TypedDict, total=False):
    parser: Required[
        Literal[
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
    ]
    """Prebuilt parser to run.

    Each one accepts specific URLs and returns its result in `parsed.data`.
    `emails`, `phone-numbers`, and `links` read the rendered page and respect
    content filters; the others read their source directly, independently of content
    filters and other outputs.

    - `google-maps`: Google Maps place, search, and internal data URLs. Returns
      businesses in `data.results`. A search URL returns the places Google lists for
      the search, often more than 200 in a large city; search smaller areas with
      `/@{lat},{lng},{zoom}z` URLs to reach more. Businesses that hide their address
      have `null` address fields. Results use the country set in the URL, or the US
      when none is set, and come back with English labels.
    - `google-maps-reviews`: Google Maps place, search, and `?cid=` URLs, plus
      `search.google.com/local/reviews` URLs, so the `google_maps_url` and
      `google_reviews_url` fields of `google-maps` results work as input. Returns
      the reviews of the place in `data.reviews` (`rating`, `date`, `isoDate`,
      `snippet`, `translatedSnippet`, `likes`, `user`, `media`, `response`, `link`,
      `id`, `language`, guided ratings in `details`, and `user.isLocalGuide`), plus
      the place `featureId`, `cid`, and `sort` in `data`. `sort` and `limit` set the
      order and count; `oldest` is exact. An unknown place returns no reviews.
    - `google-play`: Play Store app details URLs
      (`play.google.com/store/apps/details?id=…`). Returns one app in `data`:
      details, developer contact, ratings, price, permissions, data safety, the
      storefront country the record describes, and `is_available` (whether the app
      is offered there). Ratings are counted per storefront, so `rating`,
      `rating_count`, and `rating_histogram` are `null` where nobody rated the app.
      The language and storefront country set in the URL apply (default English and
      the US); without a storefront country, an app not offered in the US is read
      from the country of its developer. An app Google Play does not list in the
      storefront is read from the GB storefront (the US one when GB was asked for);
      with a storefront country set, it comes back under that country with
      `is_available` false and no ratings, price or chart rank.
    - `google-play-reviews`: Same URLs as `google-play`. Returns up to the 200
      newest reviews in the language set in the URL, with developer replies, in
      `data.reviews`; an app with fewer such reviews returns them all.
    - `app-store`: App Store app URLs (`apps.apple.com/us/app/…/id…`). Returns one
      app in `data`: details, developer, ratings, price, version, and screenshots.
      The country in the path sets the storefront (default `us`).
    - `app-store-reviews`: Same URLs as `app-store`. Returns up to the 500 newest
      reviews in `data.reviews`.
    - `g2-reviews`: G2 product URLs (`g2.com/products/…`), following renamed
      products. Returns the 25 most recently published reviews in `data.reviews`
      (rating, title, likes, dislikes, `problems_solved`, reviewer role, company
      size, and industry), plus `data.product`. Keeps star-rating filters from the
      URL (`filters[nps_score][]=1` to `5`) and ignores other filters, sort orders,
      and pages.
    - `instagram-profile`: Public profile URLs (`instagram.com/{username}`). Returns
      one profile in `data`: bio, links, follower and post counts, verified and
      private flags, and `latest_posts` (up to the 12 posts at the top of the
      profile, newest first). Instagram no longer shows signed-out visitors business
      details or similar accounts, so `is_business_account`,
      `is_professional_account`, `category`, and `business_address` are `null` and
      `similar_accounts` is empty. Instagram lists pinned posts first, so posts with
      `is_pinned: true` can be older. When Instagram shows only a rounded post count
      (such as 32K), `post_count` is that rounded number and `is_post_count_rounded`
      is `true`.
    - `instagram-post`: Post and reel URLs (`/p/…`, `/reel/…`). Returns one post in
      `data`: caption, hashtags, mentions, like, comment, and view counts
      (`like_count` and `view_count` are `null` when the owner hides them; a reel's
      `view_count` is its play count, which Instagram shows signed-out visitors only
      for the owner's newest reels, so it is `null` for older ones), media URLs,
      tagged users, collaborators, location, and about the top 14 comments in
      `data.comments`.
    - `instagram-feed`: Hashtag and keyword URLs (`/explore/tags/…`, `/popular/…`)
      return the top posts; location URLs (`/explore/locations/{id}/…`) return
      recent posts. Posts are in `data.posts`; keyword posts carry only the
      shortcode, owner, thumbnail, and views, plus the caption when Instagram shows
      it. All three Instagram parsers read public data without signing in, so
      private accounts return no posts and follower lists are unavailable.
    - `tiktok-profile`: Public profile URLs (`tiktok.com/@{username}`). Returns one
      profile in `data`: nickname, bio, bio link, follower, following, like, and
      video counts, verified, private, and business flags, and business category.
      Does not list videos.
    - `tiktok-video`: Video and photo post URLs (`/@{username}/video/{id}`,
      `/@{username}/photo/{id}`). Returns one post in `data`: caption, hashtags,
      mentions, author, view, like, comment, share, save, and repost counts,
      duration, thumbnail, a `video_url` that downloads without cookies,
      `image_urls` for photo posts, music, location, and ad, paid-partnership, and
      AI-generated flags.
    - `tiktok-feed`: Profile (`tiktok.com/@{username}`) and hashtag (`/tag/{name}`)
      URLs. Returns videos in the `tiktok-video` shape in `data.videos`: up to the
      latest 15 from a profile, or up to the top 30 from a hashtag. TikTok sometimes
      leaves a few videos out of a page, so fewer can come back.
    - `tiktok-comments`: Video and photo post URLs. Returns the first 20 comments in
      `data.comments`: text, `posted_at`, like and reply counts, whether the author
      liked it, and the commenter.
    - `tiktok-followers`, `tiktok-following`: Profile URLs. Return up to 30 accounts
      in `data.users`, in the `tiktok-profile` shape.
    - `tiktok-user-search`: User search URLs (`/search/user?q={query}`). Returns the
      top 10 accounts in `data.users`: `id`, `username`, `nickname`, `biography`,
      `avatar_url`, `sec_uid`, `follower_count`, `like_count`, and `is_verified`.
      The TikTok parsers accept `tiktok.com`, `www.tiktok.com`, and `m.tiktok.com`
      URLs, not short links (`vm.tiktok.com`, `vt.tiktok.com`, `tiktok.com/t/…`).
    - `reddit-post`: Post URLs (`reddit.com/r/{subreddit}/comments/{id}`,
      `reddit.com/comments/{id}`, `redd.it/{id}`). Returns the post in `data.post`:
      title, body as Markdown, type (`text`, `link`, `image`, `gallery`, or
      `video`), `link_url`, subreddit, author, flairs, score, `upvote_ratio`,
      comment and crosspost counts, NSFW, spoiler, locked, stickied, and archived
      flags, images (every gallery image in order), and video (an MP4 `url` plus an
      `hls_url` that carries the audio). `data.comments` holds the comment tree;
      each comment has `id`, `author`, `body` (Markdown), `score`, `posted_at`,
      `depth`, `parent_id`, `url`, `is_submitter`, `is_deleted`, and its `replies`.
      `limit` caps the total number of comments (default 100), filled shallowest
      first so whole conversations are kept, and `data.has_more_comments` says
      whether the thread has more. The `sort` in the URL (`best`, `top`, `new`,
      `controversial`, `old`, `qa`) orders the comments.
    - `reddit-search`: Search URLs (`reddit.com/search?q={query}`, or
      `reddit.com/r/{subreddit}/search?q={query}` to search one subreddit). With
      `type=link` or no `type`, returns posts in the `reddit-post` shape in
      `data.posts`, ordered by the `sort` in the URL (`relevance`, `hot`, `top`,
      `new`, `comments`) within its `t` time range (`hour`, `day`, `week`, `month`,
      `year`, `all`). `type=sr` returns communities in `data.communities` (name,
      title, description, sidebar, `subscriber_count`, `created_at`, type, NSFW and
      quarantine flags, language, category, icon and banner URLs, and allowed post
      types). `type=user` returns accounts in `data.users` (username,
      `display_name`, bio, `created_at`, post and comment karma, avatar and banner
      URLs, and verified, employee, moderator, premium, and NSFW flags). `limit`
      caps the number of results (default 100), in the order Reddit returns them,
      and `data.has_more` says whether Reddit has more.
    - `reddit-subreddit`: Subreddit URLs (`reddit.com/r/{subreddit}`, optionally
      followed by `/hot`, `/new`, `/top`, `/rising`, or `/controversial`, with `t`
      setting the time range of `top` and `controversial`, default `day`). Returns
      `data.subreddit` in the community shape of `reddit-search`, `data.rules`
      (`name`, `description`, `applies_to`, `violation_reason`, `created_at`), and
      `data.posts` in the `reddit-post` shape, ordered like the tab (default `hot`)
      with stickied posts flagged. `r/all` and `r/popular` return posts with `null`
      `subreddit` and `rules`. `limit` caps the posts (default 100) and
      `data.has_more` says whether Reddit has more. Private and quarantined
      subreddits return `WEBSITE_ACCESS_ERROR`.
    - `reddit-user`: Profile URLs (`reddit.com/user/{username}` or
      `reddit.com/u/{username}`, optionally followed by `/overview`, `/submitted`,
      or `/comments`, with `sort` set to `new`, `hot`, `top`, or `controversial` and
      `t` setting the time range of `top` and `controversial`, default `all`).
      Returns `data.user` (`id`, `username`, `display_name`, bio, `created_at`, post
      and comment karma, avatar and banner URLs, and verified, suspended, employee,
      moderator, premium, and NSFW flags), `data.trophies` (`name`, `description`,
      `icon_url`, `granted_at`, `url`), `data.moderated_communities` (`name`,
      `title`, `url`, `subscriber_count`, `icon_url`, `is_nsfw`), `data.posts` in
      the `reddit-post` shape, and `data.comments`, each with `id`, `author`, `body`
      (Markdown), `score`, `posted_at`, `edited_at`, `url`, `subreddit`, `parent_id`
      (`null` for a top-level comment), `is_submitter`, `is_stickied`,
      `distinguished`, `award_count`, and the post it was left on (`id`, `title`,
      `url`, `author`, `is_nsfw`). The overview tab returns both posts and comments;
      `submitted` returns `null` comments and `comments` returns `null` posts.
      `limit` caps posts and comments together (default 100) and `data.has_more`
      says whether Reddit has more. Users who hide their activity return empty
      lists, and suspended accounts return their profile with `null` posts and
      comments.
    - `yelp-search`: Yelp search URLs with `find_desc` and `find_loc`; `start` sets
      the result offset. Returns up to 20 ranked organic businesses in
      `data.businesses`, with `total` and `pagination`.
    - `yelp-reviews`: Yelp business URLs (`yelp.com/biz/{alias}`); optional `start`
      sets the offset. Returns up to 20 of the latest public reviews, always newest
      first, in `data.reviews`, with business details and `pagination.next_offset`.
      Each review has rating, full text, `updated_at`, and author (`id` from the
      reviewer profile URL, `url` linking to that profile, `name`, `location`, and
      `review_count`); owner replies and photos are not included. Unsupported sort
      and review filters are rejected; tracking parameters are ignored.
    - `tripadvisor-reviews`: Tripadvisor hotel, restaurant, and attraction review
      URLs (`tripadvisor.com/Hotel_Review-g{geo}-d{id}-Reviews-….html`, on any
      Tripadvisor country domain); `-or{N}-` in the path sets the offset. Returns 20
      reviews in `data.reviews` in the order Tripadvisor shows them, with
      `data.location` (`id`, `name`, `type`, `url`, `review_count`) and
      `pagination.next_offset`. Each review has `id`, `url`, `title`, full text,
      `rating`, `language`, `published_at`, `visit_month`, `helpful_votes`,
      `subratings`, `photo_urls`, `owner_response` (`text`, `published_at`,
      `author_name`), and `author` (`id`, `username`, `name`, `url`,
      `contribution_count`). An unknown location returns no reviews.
    - `amazon-search`: Amazon search URLs on amazon.com, amazon.ca, amazon.co.uk,
      amazon.de, or amazon.co.jp (`amazon.com/s?k={query}`); `page` sets the results
      page and the optional `zip` localizes prices, availability, and ads to a
      delivery ZIP or postal code in that marketplace. Prices come back in the
      marketplace's currency. Returns ranked results in `data.organic` and sponsored
      product ads in `data.paid`, each with `pos`, `asin`, `title`, `url`, `price`,
      `currency`, `rating`, `reviews_count`, `is_prime`, and `url_image`; paid
      results also carry Amazon's `ad_id` and `placement` (such as `sp_atf`, top of
      search). `data.ads` lists every other ad unit on the page in page order:
      Sponsored Brands banners, Sponsored Brands videos, sponsored product
      carousels, and display ads, each with `pos`, `type`, `placement`, `brand`,
      `headline`, `campaign_id`, `ad_id`, `advertiser_id`, `video_url`, and the
      advertised `products` in the result shape. Also returns `delivery_zip`,
      `ads_rendered` (`false` when the page came back without any ads; such pages
      are not billed), and `html` (the localized raw page).
    - `amazon-product`: Amazon product URLs on amazon.com, amazon.ca, amazon.co.uk,
      amazon.de, or amazon.co.jp (`amazon.com/dp/{ASIN}`); the optional `zip`
      localizes price, availability, and delivery to a delivery ZIP or postal code
      in that marketplace. Add `keywords` to the URL
      (`amazon.com/dp/{ASIN}?keywords=fish+oil`) to request the page as opened from
      a search for that keyword; in a batch, each URL can carry its own. Amazon
      often serves the page without its sponsored product carousels; set
      `includeAds` to `true` to retry for them. Returns `asin`, `title`, `brand`,
      `price`, `price_regular`, `currency`, `availability`, `in_stock`, `rating`,
      `reviews_count`, `seller`, `ships_from`, `delivery` (each with `date`,
      `price`, and `condition`), `delivery_zip`, `category`, `bullet_points`,
      `images`, `ads_rendered` (`false` when the returned page has no sponsored
      product carousels; such pages are still billed), and the desktop product page
      as `html`, whose sponsored carousels can come from a second request for the
      same product when `includeAds` is `true`. The page can omit the reviews
      section and A+ content (use `amazon-reviews` for reviews).
    - `amazon-pricing`: every seller offer for an Amazon product URL on amazon.com,
      amazon.ca, amazon.co.uk, or amazon.de (`amazon.com/dp/{ASIN}`), read from
      Amazon's all-offers panel; the optional `zip` localizes the Buy Box winner and
      delivery to a delivery ZIP or postal code in that marketplace. Prices come
      back in the marketplace's currency. Returns `asin`, `title`, `rating`,
      `reviews_count`, `url_image`, and `offers`, each with `buybox`, `price`,
      `currency`, `condition`, `seller`, `seller_id`, `fulfilled_by_amazon`,
      `ships_from`, `seller_rating`, `seller_ratings_count`,
      `seller_positive_percent`, and `delivery` (each with `date` and `price`).
    - `amazon-bestsellers`: Amazon Best Sellers and New Releases category URLs on
      amazon.com, amazon.ca, amazon.co.uk, or amazon.de
      (`amazon.com/gp/bestsellers/{category}`,
      `amazon.com/gp/new-releases/{category}`, or `.../zgbs/{category}/{node}`);
      `?pg=2` reads ranks 51 to 100, and the optional `zip` localizes prices to a
      delivery ZIP or postal code in that marketplace. Prices come back in the
      marketplace's currency. Returns `category`, `page`, and the page's 50 ranked
      `results`, each with `pos`, `asin`, `title`, `url`, `price`, `currency`,
      `rating`, `reviews_count`, and `url_image`.
    - `amazon-seller`: Amazon seller profile URLs on amazon.com, amazon.ca,
      amazon.co.uk, or amazon.de (`amazon.com/sp?seller={seller ID}`, or the
      `/gp/aag/main?seller=` links offers point to). Returns `seller_id`, `name`,
      `logo`, `storefront_url`, `rating`, `positive_percent`, `ratings_count` (last
      12 months), `ratings_breakdown` (rating counts by star for `last_30_days`,
      `last_90_days`, `last_12_months`, and `lifetime`), `about`, `business_name`,
      `business_address`, `phone`, and `recent_feedback`, each with `rating`,
      `text`, `author`, and `date`.
    - `amazon-reviews`: Amazon product URLs on amazon.com, amazon.ca, amazon.co.uk,
      or amazon.de (`amazon.com/dp/{ASIN}`); the summary and aspects come in the
      language of that marketplace. Returns `asin`, `url`, `rating`,
      `reviews_count`, `rating_distribution` (percent of ratings for `five_star`
      through `one_star`), `summary` (the "Customers say" overview), and `aspects`,
      each with `name`, `sentiment`, `summary`, `mentions`, `sentiment_mentions`,
      and `excerpts` (review quotes with `review_id` and `text`).
    - `poshmark-listing`: Poshmark listing URLs on poshmark.com or poshmark.ca
      (`poshmark.com/listing/{slug}-{listing ID}`). Returns `id`, `url`, `title`,
      `description`, `brand`, `department`, `category`, `subcategories`, `size`,
      `size_system`, `condition` (Poshmark's code, such as `nwt` or `ug`) and
      `condition_label`, `colors`, `style_tags`, `currency`, `price` (the current
      asking price, which for sold listings is the last asking price, not an
      accepted offer), `original_price`, `first_listed_price`, `price_drop_percent`,
      `status` (`available`, `sold_out`, or `not_for_sale`), `status_changed_at`,
      `sold_at`, `is_multi_item`, `quantity_available`, `quantity_sold`,
      `like_count`, `comment_count`, `share_count`, `has_offer`, `created_at`,
      `first_published_at`, `updated_at`, `images`, and `seller` (`username`,
      `display_handle`).
    - `poshmark-search`: Poshmark search URLs on poshmark.com or poshmark.ca
      (`poshmark.com/search?query={terms}`). Reads `query`, `availability`
      (`available` or `sold_out`), `sort_by` (such as `added_desc`, `price_asc`, or
      `price_desc`), and `brand`; other filters are ignored. Returns `query`,
      `total_count`, up to 48 `listings` with the same fields as `poshmark-listing`
      except `price_drop_percent`, and `next_page_url` for the next page.
    - `shopgoodwill-item`: ShopGoodwill item URLs
      (`shopgoodwill.com/item/{item ID}`), open or ended. Returns `id`, `url`,
      `title`, `description_html`, `category_id`, `category_path`, `seller` (`id`,
      `name`, `city`, `state`), `status` (`active`, `sold`, or `ended_unsold`),
      `is_auction`, `current_price`, `sold_price` (the winning bid or Buy Now price,
      `null` unless sold), `starting_price`, `buy_now_price`, `minimum_bid`,
      `bid_increment`, `bid_count`, `has_reserve`, `is_reserve_met`, `quantity`,
      `start_time` and `end_time` (Pacific time without an offset), `shipping_price`
      (`null` when ShopGoodwill quotes shipping from the buyer's ZIP code at
      checkout, or for pickup-only items), `handling_price`, `is_pickup_only`,
      `images`, and `bids` (`amount`, `time`, `is_buy_now`, `is_winning`; bidder
      names are left out).
    - `shopgoodwill-search`: ShopGoodwill search URLs as the site builds them
      (`shopgoodwill.com/categories/listing?st={terms}`), with the same query keys,
      for example `sca=true` and `cadb={days}` for auctions closed in the last days,
      `col` and `desc` for sorting, `p` and `ps` for paging. Returns `total_count`,
      `page`, up to `ps` (default 40) `items` with `id`, `url`, `title`, `category`,
      `category_path`, `current_price`, `buy_now_price`, `bid_count`, `has_ended`,
      `start_time`, `end_time`, `shipping_price` (`null` when quoted at checkout;
      pickup-only items can show a nominal price), `image`, and `seller_id`, and
      `next_page_url`. Whether a closed auction sold is only in `shopgoodwill-item`.
    - `goat-product`: GOAT product URLs (`goat.com/sneakers/{slug}` or
      `goat.com/apparel/{slug}`, optionally with a locale such as `/en-us/`).
      Returns `id`, `slug`, `url`, `name`, `brand`, `sku`, `colorway`, `color`,
      `nickname`, `designer`, `silhouette`, `gender`, `category`, `product_type`,
      `taxonomy`, `retail_price`, `release_date`, `story`, `size_unit`, `status`,
      `images`, `currency` (`USD`), and `offers`, one per size, shoe condition
      (`new_no_defects`, `new_with_defects`, or `used`) and box condition, each with
      `size`, `shoe_condition`, `box_condition`, `lowest_price`,
      `instant_ship_lowest_price`, `last_sold_price`, and `stock_status`. Prices are
      US prices in dollars, `null` when there is none.
    - `goat-search`: GOAT search URLs (`goat.com/search?query={terms}`, optionally
      with `page`). Returns `query`, `total_count`, `page`, up to 48 `products` with
      `id`, `slug`, `url`, `title`, `brand`, `image`, `retail_price`,
      `lowest_price`, `instant_ship_lowest_price`, `is_under_retail`, `in_stock`,
      `release_date`, `category`, `product_type`, `silhouette`, and `gender`, and
      `next_page_url`.
    - `stockx-product`: StockX product URLs (`stockx.com/{slug}`, optionally with a
      locale such as `/en-gb/`). Returns `id`, `slug`, `url`, `title`, `brand`,
      `model`, `category`, `gender`, `condition`, `style_id`, `colorway`,
      `retail_price`, `release_date`, `description`, `image`, `images_360`,
      `currency` (`USD`), `market` for the whole product and `variants` for each
      size (`id`, `size`), each with `lowest_ask`, `highest_bid`, `ask_count`,
      `bid_count`, `last_sale`, and `last_sale_change_percent`, and `recent_sales`,
      the last 50 sales with `amount`, `size`, `sold_at`, and `order_type`. Prices
      are US market prices in dollars.
    - `stockx-search`: StockX search URLs (`stockx.com/search?s={terms}`, optionally
      with `page`). Returns `query`, `total_count` (StockX stops at 1,000), `page`,
      up to 40 `products` with `id`, `slug`, `url`, `title`, `brand`, `category`,
      `image`, `release_date`, `lowest_ask`, `highest_bid`, `last_sale`,
      `sales_last_72_hours`, `sales_last_90_days`, `annual_average_price`,
      `annual_volatility`, and `annual_price_premium`, and `next_page_url`.
    - `farfetch-product`: Farfetch product URLs
      (`farfetch.com/shopping/{department}/{slug}-item-{product ID}.aspx`,
      optionally with a locale such as `/uk/`). Returns `id`, `url`, `status`
      (`online`, or `offline` or `obsolete` for products Farfetch no longer sells,
      which come back with no other data), `brand`, `name`, `gender`, `images`,
      `currency` (`USD`), `lowest_price` (the lowest in-stock price, `null` when
      sold out), and `offers`, one per in-stock size, each with `size`,
      `full_price`, `final_price`, `price_type` (`FULL` or `SALE`), `quantity`,
      `merchant` (`id`, `name`), and `stock_type` (`INTERNATIONAL` or `LOCAL`).
      Prices are US prices in dollars whatever the URL's locale.
    - `farfetch-search`: Farfetch search URLs
      (`farfetch.com/shopping/{women, men or kids}/search/items.aspx?q={terms}`,
      optionally with `page`); other filters and sorting are ignored. Returns
      `query`, `department`, `total_count`, `page`, up to 90 `products` with `id`,
      `url`, `brand`, `name`, `image`, `currency`, `full_price`, `final_price`,
      `price_type`, and `stock_quantity`, and `next_page_url`.
    - `ebay-listing`: eBay item URLs (`ebay.com/itm/{item ID}`, on an
      English-language eBay site: com, co.uk, com.au, ca, ie, com.sg, com.my, com.hk
      or ph; optionally with `?var={variation ID}`). Returns one listing in `data`,
      read from the item page and the seller description: `external_id`,
      `listing_type` (`active`, `sold`, or `ended`), `ended_reason` (`sold`,
      `ended_unsold`, or `out_of_stock`), `buying_format` (`auction`, `best_offer`,
      or `fixed_price`), best-offer flags, `price_native` and `currency` in the
      listing currency (`price_converted_native` when eBay converts it), list price
      and discount, bid count, reserve, auction end, `ended_at` and `sold_at`,
      shipping cost, service, item location and import charges, quantity sold and
      available, watchers, views, and carts in `demand`, `title`, `subtitle`,
      `description` (plain text, up to 8,000 characters), `brand`, condition
      (`condition_raw`, `condition_id`, `condition_notes`), Authenticity Guarantee
      and Top Rated Plus flags, returns, product rating, category id and path,
      `identifiers` and `specs` from the item specifics, variations with
      per-variation price and stock, `seller` (handle, store, feedback, member
      since, items sold), and up to 24 photos in `image_urls` and `media`. Fields
      eBay does not show for a listing are `null` or empty.
    - `ebay-search`: eBay search URLs (`ebay.com/sch/i.html?_nkw={terms}`, on the
      same eBay sites as `ebay-listing`), with the filters, sort, page size (`_ipg`)
      and page (`_pgn`) set in the URL. Returns `query_context` (`query`,
      `effective_query`, `query_rewritten`, `category_id`, `applied_filters`,
      `pagination` with `total_results_est` and `next_page_url`, and `facets`:
      categories, conditions and brands with counts, and price buckets) and `items`,
      the results matching the whole query in page order, in the `ebay-listing`
      shape plus `serp_position`, `is_sponsored`, and `extensions` (the badge
      strings on the result card). Fields a result card does not show are `null` or
      empty. eBay sends searches for sold or completed listings (`LH_Sold=1` or
      `LH_Complete=1`) to its sign-in page; those return `WEBSITE_BLOCKED`, while a
      search with no results returns empty `items`.
    - `emails`: Any page. Returns its email addresses in `data.emails`
      (`[{ email }]`), read from `mailto:` links, Cloudflare-protected addresses,
      and visible text.
    - `phone-numbers`: Any page. Returns its valid phone numbers in E.164 format in
      `data.phone_numbers` (`[{ phone }]`), read from `tel:` links and visible text.
      Numbers without a country code are read for the country of the site TLD (US by
      default).
    - `links`: Any page. Returns its unique HTTP and HTTPS links as absolute URLs in
      `data.links` (`[{ url, text }]`). `text` falls back to `aria-label` or image
      alt text and is `null` when a link has none.
    """

    type: Required[Literal["prebuilt"]]
    """Use a prebuilt parser instead of custom rules."""

    include_ads: Annotated[bool, PropertyInfo(alias="includeAds")]
    """
    Set to `true` to retry `amazon-product` pages that come back without sponsored
    product carousels, which can add up to 40 seconds. Defaults to `false`. Only
    this parser accepts it.
    """

    limit: int
    """Maximum number of reviews, comments, or posts to return.

    Defaults to 100. Works with `google-maps-reviews` and the Reddit parsers.
    """

    sort: Literal["newest", "oldest", "relevant", "highest", "lowest"]
    """
    Order of reviews for `google-maps-reviews`: `newest` (default), `oldest`,
    `relevant`, `highest`, or `lowest`. Only this parser accepts it.
    """

    zip: str
    """
    Delivery ZIP or postal code that `amazon-search`, `amazon-product`,
    `amazon-pricing`, and `amazon-bestsellers` localize prices, availability,
    delivery, offers, and ads to, in the format of the URL's marketplace (for
    example `10001`, `M5V 2T6`, `SW1A 1AA`, or `10115`). Without it, amazon.com
    picks a location from the exit IP and the other marketplaces deliver to their
    capital (`M5V 2T6`, `EC1A 1BB`, `10115`). Only these parsers accept it.
    """


InputScrapeDataBatchUnifiedScrapeDataParseParams: TypeAlias = Union[
    InputScrapeDataBatchUnifiedScrapeDataParseParamsCustomParser,
    InputScrapeDataBatchUnifiedScrapeDataParseParamsPrebuiltParser,
]


class InputScrapeDataBatchUnifiedScrapeDataProductParams(TypedDict, total=False):
    """Options for the `product` output. Use with `formats.product: true`."""

    dedupe_images: Annotated[bool, PropertyInfo(alias="dedupeImages")]
    """Drop duplicate product images and keep the largest copy."""

    use_ai_fallback: Annotated[bool, PropertyInfo(alias="useAIFallback")]
    """Ignored. The AI fallback runs automatically."""


class InputScrapeDataBatchUnifiedScrapeDataScreenshotParamsAreaElement(TypedDict, total=False):
    selector: Required[str]
    """CSS selector matching exactly one visible element."""


class InputScrapeDataBatchUnifiedScrapeDataScreenshotParamsAreaRectangle(TypedDict, total=False):
    """Rectangle to capture, in pixels from the document origin."""

    height: Required[int]
    """Height of the capture in pixels."""

    width: Required[int]
    """Width of the capture in pixels."""

    x: Required[int]
    """Left edge of the capture, in pixels from the document origin."""

    y: Required[int]
    """Top edge of the capture, in pixels from the document origin."""


InputScrapeDataBatchUnifiedScrapeDataScreenshotParamsArea: TypeAlias = Union[
    Literal["viewport", "fullPage"],
    InputScrapeDataBatchUnifiedScrapeDataScreenshotParamsAreaElement,
    InputScrapeDataBatchUnifiedScrapeDataScreenshotParamsAreaRectangle,
]


class InputScrapeDataBatchUnifiedScrapeDataScreenshotParams(TypedDict, total=False):
    """Options for the `screenshot` output. Use with `formats.screenshot: true`."""

    area: InputScrapeDataBatchUnifiedScrapeDataScreenshotParamsArea
    """What to capture: `viewport`, `fullPage`, one element, or a rectangle.

    Up to 40 megapixels.
    """

    format: Literal["png", "jpeg", "webp"]
    """Image format for the screenshot."""


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionPerform(TypedDict, total=False):
    action: Required[str]
    """One browser instruction, such as clicking a button or entering text."""

    type: Required[Literal["perform"]]
    """Follow a plain-language instruction."""


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionScroll(TypedDict, total=False):
    type: Required[Literal["scroll"]]
    """Scroll the page or a container."""

    amount: Union[int, Literal["viewport", "max"]]
    """
    Distance per scroll step: a number of pixels, one `viewport`, or `max` to reach
    the end.
    """

    direction: Literal["down", "up", "left", "right"]
    """Direction to scroll."""

    max_scrolls: Annotated[int, PropertyInfo(alias="maxScrolls")]
    """Maximum number of scroll steps for this action."""

    selector: str
    """CSS selector of the container to scroll. Omit to scroll the page."""


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionWait(TypedDict, total=False):
    milliseconds: Required[int]
    """How long to pause before the next action, in milliseconds."""

    type: Required[Literal["wait"]]
    """Pause for a fixed time."""


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionWaitFor(TypedDict, total=False):
    selector: Required[str]
    """CSS selector to wait for before continuing."""

    type: Required[Literal["waitFor"]]
    """Wait for an element matching `selector`."""


InputScrapeDataBatchUnifiedScrapeDataSharedParamsAction: TypeAlias = Union[
    InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionPerform,
    InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionScroll,
    InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionWait,
    InputScrapeDataBatchUnifiedScrapeDataSharedParamsActionWaitFor,
]


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsCustomProxy(TypedDict, total=False):
    """Your own HTTP proxy.

    The page is fetched only through it, uncached. Can't be combined with `country`, `profile`, `productParams.dedupeImages`, or prebuilt parsers other than `emails`, `phone-numbers`, and `links`.
    """

    host: Required[str]
    """Public hostname or IPv4 address of the proxy, without protocol or port."""

    port: Required[int]
    """Port the proxy listens on, from 1 to 65535."""

    password: str
    """Password for proxy authentication, if it needs one."""

    username: str
    """Username for proxy authentication, if it needs one."""


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsParsersPdf(TypedDict, total=False):
    """Page range, OCR, and page markers for PDFs."""

    end_page: Annotated[int, PropertyInfo(alias="endPage")]
    """Last page to parse. Defaults to the end of the document."""

    include_numbered_pages: Annotated[bool, PropertyInfo(alias="includeNumberedPages")]
    """
    Start each PDF page with a `<!-- page N -->` marker, where `N` is the original
    page number. Skips the cache.
    """

    ocr: Literal["off", "auto"]
    """`auto` reads scanned pages with OCR. Adds 1 credit per page read."""

    start_page: Annotated[int, PropertyInfo(alias="startPage")]
    """First page to parse, starting at 1."""


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsParsers(TypedDict, total=False):
    """Options for parsing documents such as PDFs."""

    pdf: InputScrapeDataBatchUnifiedScrapeDataSharedParamsParsersPdf
    """Page range, OCR, and page markers for PDFs."""


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsProfileExisting(TypedDict, total=False):
    profile_id: Required[Annotated[str, PropertyInfo(alias="profileId")]]
    """ID of the browser profile, from `profile.id` in an earlier scrape response."""

    type: Required[Literal["existing"]]
    """Reuse a saved browser profile."""


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsProfileNew(TypedDict, total=False):
    identifier: Required[str]
    """Username or email address for the website."""

    password: Required[str]
    """Password for the website. Used to sign in and never stored."""

    type: Required[Literal["new"]]
    """Sign in and save a new browser profile."""

    description: str
    """Label for the profile, shown by `GET /org/browser/profiles`."""


InputScrapeDataBatchUnifiedScrapeDataSharedParamsProfile: TypeAlias = Union[
    InputScrapeDataBatchUnifiedScrapeDataSharedParamsProfileExisting,
    InputScrapeDataBatchUnifiedScrapeDataSharedParamsProfileNew,
]


class InputScrapeDataBatchUnifiedScrapeDataSharedParamsViewport(TypedDict, total=False):
    """Browser window size in pixels.

    Defaults to 1920 × 1080. If you set only one side, `width` defaults to 1440 and `height` to 900.
    """

    height: int
    """Browser viewport height in pixels."""

    width: int
    """Browser viewport width in pixels."""


class InputScrapeDataBatchUnifiedScrapeDataSharedParams(TypedDict, total=False):
    """Browser and content settings for every output."""

    actions: Iterable[InputScrapeDataBatchUnifiedScrapeDataSharedParamsAction]
    """Browser steps to run, in order, before capture.

    Requires pay as you go or a subscription. Skips the cache. On synchronous
    scrapes, returning requested HTML, a screenshot, or both after a failed or
    skipped step incurs a single 2-credit base charge. Normal burst pricing and
    exemptions apply.
    """

    country: str
    """Country to scrape from, as an ISO 3166-1 alpha-2 code such as `US`."""

    custom_proxy: Annotated[
        InputScrapeDataBatchUnifiedScrapeDataSharedParamsCustomProxy, PropertyInfo(alias="customProxy")
    ]
    """Your own HTTP proxy.

    The page is fetched only through it, uncached. Can't be combined with `country`,
    `profile`, `productParams.dedupeImages`, or prebuilt parsers other than
    `emails`, `phone-numbers`, and `links`.
    """

    dismiss_cookies: Annotated[bool, PropertyInfo(alias="dismissCookies")]
    """Accept cookie banners before actions and capture."""

    dismiss_popups: Annotated[bool, PropertyInfo(alias="dismissPopups")]
    """Close other popups before actions and capture."""

    exclude_selectors: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludeSelectors")]
    """Remove elements matching these CSS selectors. Overrides `includeSelectors`."""

    headers: Dict[str, str]
    """HTTP headers to send to the site. Skips the cache."""

    include_frames: Annotated[Union[bool, Literal["auto"]], PropertyInfo(alias="includeFrames")]
    """Which iframes to include in HTML and text outputs.

    `auto` includes the ones that hold page content and skips ads and widgets.
    `true` includes every iframe; `false` includes none.
    """

    include_selectors: Annotated[SequenceNotStr[str], PropertyInfo(alias="includeSelectors")]
    """Keep only elements matching these CSS selectors."""

    main_content_only: Annotated[bool, PropertyInfo(alias="mainContentOnly")]
    """Keep only the main content, without navigation, headers, footers, or sidebars.

    Does not affect `screenshot`, `bytes`, or `product`.
    """

    parsers: InputScrapeDataBatchUnifiedScrapeDataSharedParamsParsers
    """Options for parsing documents such as PDFs."""

    profile: InputScrapeDataBatchUnifiedScrapeDataSharedParamsProfile
    """Scrape as a signed-in user.

    Create a profile with `type: "new"` and your credentials, then reuse it with
    `type: "existing"`. Requires an HTTPS URL and either pay as you go or a
    subscription. Can't be combined with ZDR, custom headers, `formats.bytes`, or
    prebuilt parsers other than `emails`, `phone-numbers`, and `links`.
    """

    settle_animations: Annotated[bool, PropertyInfo(alias="settleAnimations")]
    """Let CSS animations finish before capture. Defaults to `true` for screenshots."""

    theme: Literal["light", "dark"]
    """View the page in light or dark mode."""

    viewport: InputScrapeDataBatchUnifiedScrapeDataSharedParamsViewport
    """Browser window size in pixels.

    Defaults to 1920 × 1080. If you set only one side, `width` defaults to 1440 and
    `height` to 900.
    """

    wait_for: Annotated[Union[int, str], PropertyInfo(alias="waitFor")]
    """Time to wait before capture, in milliseconds, or a CSS selector to wait for.

    Defaults to 500 ms, or 2000 ms when `includeFrames` is `true` or the URL ends in
    `.xml`.
    """


class InputScrapeDataBatchUnifiedScrapeDataTimeoutOpts(TypedDict, total=False):
    """
    Time limit for each page, with the same behavior and defaults as in `POST /web/scrape`.
    """

    milliseconds: Required[int]
    """Time limit in milliseconds."""

    behavior: Literal["fail", "return-partial"]
    """`fail` returns 408 at the deadline.

    `return-partial` returns whatever finished in time. `return-partial` requires at
    least 5000 ms. On `POST /web/scrape`, a single late output fails with
    `REQUEST_TIMEOUT` inside a 200 response either way.
    """


class InputScrapeDataBatchUnifiedScrapeData(TypedDict, total=False):
    """
    The same formats and options as `POST /web/scrape`, with `urls` in place of `url`. Options apply to every page.
    """

    formats: Required[InputScrapeDataBatchUnifiedScrapeDataFormats]
    """Outputs to return. Turn on as many as you need in one request."""

    urls: Required[Iterable[InputScrapeDataBatchUnifiedScrapeDataURL]]
    """Pages to scrape, up to 100,000."""

    changes_params: Annotated[InputScrapeDataBatchUnifiedScrapeDataChangesParams, PropertyInfo(alias="changesParams")]
    """Options for the `changes` output. Use with `formats.changes: true`."""

    highlights_params: Annotated[
        InputScrapeDataBatchUnifiedScrapeDataHighlightsParams, PropertyInfo(alias="highlightsParams")
    ]
    """Query for the `highlights` output. Required with `formats.highlights: true`."""

    image_params: Annotated[InputScrapeDataBatchUnifiedScrapeDataImageParams, PropertyInfo(alias="imageParams")]
    """Options for the `images` output. Use with `formats.images: true`."""

    json_params: Annotated[InputScrapeDataBatchUnifiedScrapeDataJsonParams, PropertyInfo(alias="jsonParams")]
    """Schema and instructions for the `json` output.

    Required with `formats.json: true`.
    """

    markdown_params: Annotated[
        InputScrapeDataBatchUnifiedScrapeDataMarkdownParams, PropertyInfo(alias="markdownParams")
    ]
    """Options for the `markdown` output. Use with `formats.markdown: true`."""

    max_age_ms: Annotated[int, PropertyInfo(alias="maxAgeMs")]
    """Maximum age of a cached result, in milliseconds.

    `0` always fetches fresh. Defaults to 3 days.
    """

    network_params: Annotated[InputScrapeDataBatchUnifiedScrapeDataNetworkParams, PropertyInfo(alias="networkParams")]
    """URL patterns for the `network` output. Required with `formats.network: true`."""

    parse_params: Annotated[InputScrapeDataBatchUnifiedScrapeDataParseParams, PropertyInfo(alias="parseParams")]
    """Your own CSS rules or a prebuilt parser, for the `parsed` output.

    Required with `formats.parse: true`.
    """

    product_params: Annotated[InputScrapeDataBatchUnifiedScrapeDataProductParams, PropertyInfo(alias="productParams")]
    """Options for the `product` output. Use with `formats.product: true`."""

    screenshot_params: Annotated[
        InputScrapeDataBatchUnifiedScrapeDataScreenshotParams, PropertyInfo(alias="screenshotParams")
    ]
    """Options for the `screenshot` output. Use with `formats.screenshot: true`."""

    shared_params: Annotated[InputScrapeDataBatchUnifiedScrapeDataSharedParams, PropertyInfo(alias="sharedParams")]
    """Browser and content settings for every output."""

    tags: SequenceNotStr[str]
    """Labels for this request.

    Filter usage and logs by them in the dashboard or with `GET /org/logs`.
    """

    timeout_opts: Annotated[InputScrapeDataBatchUnifiedScrapeDataTimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """
    Time limit for each page, with the same behavior and defaults as in
    `POST /web/scrape`.
    """

    zdr: Literal["disabled"]
    """Not available for batches, because batches store their results.

    `enabled` returns `ZDR_NOT_SUPPORTED`.
    """


class InputScrapeDataMarkdownURL(TypedDict, total=False):
    """A page to scrape, with optional `itemId` and `meta` to match it to its result."""

    url: Required[str]
    """URL of the page."""

    item_id: Annotated[str, PropertyInfo(alias="itemId")]
    """Your ID for this page, returned with its result.

    The same URL can use different IDs.
    """

    meta: Dict[str, object]
    """Custom JSON returned unchanged with this page's result."""


class InputScrapeDataMarkdownOptionsPdf(TypedDict, total=False):
    """Whether to parse PDFs and which pages to read."""

    end: int
    """Last page to parse. Defaults to the end of the document."""

    ocr: bool
    """Read scanned PDF pages with OCR. Pages that already have text are kept as is."""

    should_parse: Annotated[bool, PropertyInfo(alias="shouldParse")]
    """Parse PDF URLs. When false, PDFs fail with `PDF_SKIPPED`."""

    start: int
    """First page to parse, starting at 1."""


class InputScrapeDataMarkdownOptions(TypedDict, total=False):
    """Options for Markdown output."""

    country: Literal[
        "ad",
        "ae",
        "af",
        "ag",
        "ai",
        "al",
        "am",
        "ao",
        "ar",
        "at",
        "au",
        "aw",
        "az",
        "ba",
        "bb",
        "bd",
        "be",
        "bf",
        "bg",
        "bh",
        "bi",
        "bj",
        "bm",
        "bn",
        "bo",
        "bq",
        "br",
        "bs",
        "bw",
        "by",
        "bz",
        "ca",
        "cd",
        "cf",
        "cg",
        "ch",
        "ci",
        "cl",
        "cm",
        "cn",
        "co",
        "cr",
        "cv",
        "cw",
        "cy",
        "cz",
        "de",
        "dj",
        "dk",
        "dm",
        "do",
        "dz",
        "ec",
        "ee",
        "eg",
        "es",
        "et",
        "fi",
        "fj",
        "fr",
        "ga",
        "gb",
        "gd",
        "ge",
        "gf",
        "gg",
        "gh",
        "gm",
        "gn",
        "gp",
        "gq",
        "gr",
        "gt",
        "gu",
        "gw",
        "gy",
        "hk",
        "hn",
        "hr",
        "ht",
        "hu",
        "id",
        "ie",
        "il",
        "im",
        "in",
        "iq",
        "ir",
        "is",
        "it",
        "je",
        "jm",
        "jo",
        "jp",
        "ke",
        "kg",
        "kh",
        "kn",
        "kr",
        "kw",
        "ky",
        "kz",
        "la",
        "lb",
        "lc",
        "lk",
        "lr",
        "ls",
        "lt",
        "lu",
        "lv",
        "ly",
        "ma",
        "mc",
        "md",
        "me",
        "mf",
        "mg",
        "mk",
        "ml",
        "mm",
        "mn",
        "mo",
        "mq",
        "mr",
        "mt",
        "mu",
        "mv",
        "mw",
        "mx",
        "my",
        "mz",
        "na",
        "nc",
        "ne",
        "ng",
        "ni",
        "nl",
        "no",
        "np",
        "nz",
        "om",
        "pa",
        "pe",
        "pf",
        "pg",
        "ph",
        "pk",
        "pl",
        "pr",
        "ps",
        "pt",
        "py",
        "qa",
        "re",
        "ro",
        "rs",
        "ru",
        "rw",
        "sa",
        "sc",
        "sd",
        "se",
        "sg",
        "si",
        "sk",
        "sl",
        "sm",
        "sn",
        "so",
        "sr",
        "ss",
        "st",
        "sv",
        "sx",
        "sy",
        "sz",
        "tc",
        "td",
        "tg",
        "th",
        "tj",
        "tl",
        "tm",
        "tn",
        "tr",
        "tt",
        "tw",
        "tz",
        "ua",
        "ug",
        "us",
        "uy",
        "uz",
        "vc",
        "ve",
        "vg",
        "vi",
        "vn",
        "ye",
        "yt",
        "za",
        "zm",
        "zw",
    ]
    """Country to fetch from, as an ISO 3166-1 alpha-2 code."""

    exclude_selectors: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="excludeSelectors")]
    """Remove elements matching these CSS selectors.

    Applied after `includeSelectors`, so an element matching both is removed.
    """

    include_html: Annotated[bool, PropertyInfo(alias="includeHTML")]
    """Also return each page's HTML in `html`."""

    include_images: Annotated[bool, PropertyInfo(alias="includeImages")]
    """Include image references in the Markdown (`html-conversion` only)."""

    include_links: Annotated[bool, PropertyInfo(alias="includeLinks")]
    """Include links in the Markdown (`html-conversion` only)."""

    include_selectors: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="includeSelectors")]
    """Keep only elements matching these CSS selectors.

    Filtered pages ignore `maxAgeMs`.
    """

    max_age_ms: Annotated[Optional[int], PropertyInfo(alias="maxAgeMs")]
    """Maximum cache age in milliseconds.

    Defaults to 3 days (259200000 ms). Maximum: 1 year (31536000000 ms). `0` fetches
    fresh.
    """

    pdf: InputScrapeDataMarkdownOptionsPdf
    """Whether to parse PDFs and which pages to read."""

    settle_animations: Annotated[bool, PropertyInfo(alias="settleAnimations")]
    """Wait for CSS animations to finish before extracting, on browser-rendered pages."""

    shorten_base64_images: Annotated[bool, PropertyInfo(alias="shortenBase64Images")]
    """Shorten inline base64 image data (`html-conversion` only)."""

    source_preference: Annotated[
        List[Literal["html-conversion", "markdown-direct"]], PropertyInfo(alias="sourcePreference")
    ]
    """Where to get the Markdown, in order of preference.

    `html-conversion` converts the page; `markdown-direct` uses Markdown the site
    publishes.
    """

    use_main_content_only: Annotated[bool, PropertyInfo(alias="useMainContentOnly")]
    """Return the main content without navigation or footers."""

    wait_for_ms: Annotated[int, PropertyInfo(alias="waitForMs")]
    """How long to wait after initial page load, in milliseconds. `0` waits 500 ms."""


class InputScrapeDataMarkdown(TypedDict, total=False):
    """Scrape the listed pages as Markdown."""

    format: Required[Literal["markdown"]]
    """Return page content as Markdown."""

    urls: Required[Iterable[InputScrapeDataMarkdownURL]]
    """Pages to scrape, up to 100,000."""

    options: InputScrapeDataMarkdownOptions
    """Options for Markdown output."""


class InputScrapeDataHtmlurL(TypedDict, total=False):
    """A page to scrape, with optional `itemId` and `meta` to match it to its result."""

    url: Required[str]
    """URL of the page."""

    item_id: Annotated[str, PropertyInfo(alias="itemId")]
    """Your ID for this page, returned with its result.

    The same URL can use different IDs.
    """

    meta: Dict[str, object]
    """Custom JSON returned unchanged with this page's result."""


class InputScrapeDataHTMLOptionsPdf(TypedDict, total=False):
    """Whether to parse PDFs and which pages to read."""

    end: int
    """Last page to parse. Defaults to the end of the document."""

    ocr: bool
    """Read scanned PDF pages with OCR. Pages that already have text are kept as is."""

    should_parse: Annotated[bool, PropertyInfo(alias="shouldParse")]
    """Parse PDF URLs. When false, PDFs fail with `PDF_SKIPPED`."""

    start: int
    """First page to parse, starting at 1."""


class InputScrapeDataHTMLOptions(TypedDict, total=False):
    """Options for HTML output."""

    country: Literal[
        "ad",
        "ae",
        "af",
        "ag",
        "ai",
        "al",
        "am",
        "ao",
        "ar",
        "at",
        "au",
        "aw",
        "az",
        "ba",
        "bb",
        "bd",
        "be",
        "bf",
        "bg",
        "bh",
        "bi",
        "bj",
        "bm",
        "bn",
        "bo",
        "bq",
        "br",
        "bs",
        "bw",
        "by",
        "bz",
        "ca",
        "cd",
        "cf",
        "cg",
        "ch",
        "ci",
        "cl",
        "cm",
        "cn",
        "co",
        "cr",
        "cv",
        "cw",
        "cy",
        "cz",
        "de",
        "dj",
        "dk",
        "dm",
        "do",
        "dz",
        "ec",
        "ee",
        "eg",
        "es",
        "et",
        "fi",
        "fj",
        "fr",
        "ga",
        "gb",
        "gd",
        "ge",
        "gf",
        "gg",
        "gh",
        "gm",
        "gn",
        "gp",
        "gq",
        "gr",
        "gt",
        "gu",
        "gw",
        "gy",
        "hk",
        "hn",
        "hr",
        "ht",
        "hu",
        "id",
        "ie",
        "il",
        "im",
        "in",
        "iq",
        "ir",
        "is",
        "it",
        "je",
        "jm",
        "jo",
        "jp",
        "ke",
        "kg",
        "kh",
        "kn",
        "kr",
        "kw",
        "ky",
        "kz",
        "la",
        "lb",
        "lc",
        "lk",
        "lr",
        "ls",
        "lt",
        "lu",
        "lv",
        "ly",
        "ma",
        "mc",
        "md",
        "me",
        "mf",
        "mg",
        "mk",
        "ml",
        "mm",
        "mn",
        "mo",
        "mq",
        "mr",
        "mt",
        "mu",
        "mv",
        "mw",
        "mx",
        "my",
        "mz",
        "na",
        "nc",
        "ne",
        "ng",
        "ni",
        "nl",
        "no",
        "np",
        "nz",
        "om",
        "pa",
        "pe",
        "pf",
        "pg",
        "ph",
        "pk",
        "pl",
        "pr",
        "ps",
        "pt",
        "py",
        "qa",
        "re",
        "ro",
        "rs",
        "ru",
        "rw",
        "sa",
        "sc",
        "sd",
        "se",
        "sg",
        "si",
        "sk",
        "sl",
        "sm",
        "sn",
        "so",
        "sr",
        "ss",
        "st",
        "sv",
        "sx",
        "sy",
        "sz",
        "tc",
        "td",
        "tg",
        "th",
        "tj",
        "tl",
        "tm",
        "tn",
        "tr",
        "tt",
        "tw",
        "tz",
        "ua",
        "ug",
        "us",
        "uy",
        "uz",
        "vc",
        "ve",
        "vg",
        "vi",
        "vn",
        "ye",
        "yt",
        "za",
        "zm",
        "zw",
    ]
    """Country to fetch from, as an ISO 3166-1 alpha-2 code."""

    exclude_selectors: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="excludeSelectors")]
    """Remove elements matching these CSS selectors.

    Applied after `includeSelectors`, so an element matching both is removed.
    """

    include_selectors: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="includeSelectors")]
    """Keep only elements matching these CSS selectors.

    Filtered pages ignore `maxAgeMs`.
    """

    max_age_ms: Annotated[Optional[int], PropertyInfo(alias="maxAgeMs")]
    """Maximum cache age in milliseconds.

    Defaults to 3 days (259200000 ms). Maximum: 1 year (31536000000 ms). `0` fetches
    fresh.
    """

    pdf: InputScrapeDataHTMLOptionsPdf
    """Whether to parse PDFs and which pages to read."""

    settle_animations: Annotated[bool, PropertyInfo(alias="settleAnimations")]
    """Wait for CSS animations to finish before extracting, on browser-rendered pages."""

    use_main_content_only: Annotated[bool, PropertyInfo(alias="useMainContentOnly")]
    """Return the main content without navigation or footers."""

    wait_for_ms: Annotated[int, PropertyInfo(alias="waitForMs")]
    """How long to wait after initial page load, in milliseconds. `0` waits 500 ms."""


class InputScrapeDataHTML(TypedDict, total=False):
    """Scrape the listed pages as HTML."""

    format: Required[Literal["html"]]
    """Return page content as HTML."""

    urls: Required[Iterable[InputScrapeDataHtmlurL]]
    """Pages to scrape, up to 100,000."""

    options: InputScrapeDataHTMLOptions
    """Options for HTML output."""


InputScrapeData: TypeAlias = Union[InputScrapeDataBatchUnifiedScrapeData, InputScrapeDataMarkdown, InputScrapeDataHTML]


class InputScrape(TypedDict, total=False):
    """Scrape a list of up to 100,000 URLs."""

    data: Required[InputScrapeData]
    """URLs to scrape, with the formats and options to apply to each page."""

    mode: Required[Literal["scrape"]]
    """Scrape the pages in `data.urls`."""


class InputCrawlDataBatchUnifiedCrawlDataFormats(TypedDict, total=False):
    """Outputs to return. Turn on as many as you need in one request."""

    bytes: bool
    """Return the original file or response body, untouched."""

    changes: bool
    """Report whether the page changed since your last scrape.

    Always reads the live page, so `maxAgeMs` is ignored. Not available with ZDR.
    """

    highlights: bool
    """Return Markdown excerpts relevant to `highlightsParams.query`."""

    html: bool
    """Return the rendered HTML."""

    images: bool
    """Return the images found on the page."""

    json: bool
    """Return structured data that matches your own schema (`jsonParams.schema`)."""

    markdown: bool
    """Return clean Markdown of the page, or a video's transcript."""

    network: bool
    """
    Return the API responses a page loads, such as the JSON behind prices, from URLs
    matching `networkParams.urls`. Raise `sharedParams.waitFor` for late data. Adds
    1 credit and skips the cache.
    """

    parse: bool
    """Return fields extracted with your CSS rules or a prebuilt parser, as `parsed`."""

    product: bool
    """Return product details such as name, price, and availability."""

    screenshot: bool
    """Return a screenshot of the page."""


class InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsExcludeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsExcludeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsExclude: TypeAlias = Union[
    InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsExcludeCrawlRegexMatcher,
    InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsExcludeCrawlProductMatcher,
]


class InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollowCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollowCrawlPaginationMatcher(TypedDict, total=False):
    """More pages of a paginated list, such as page 2 of a catalog."""

    kind: Required[Literal["pagination"]]
    """Match the further pages of a paginated list."""


class InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollowCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollow: TypeAlias = Union[
    InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollowCrawlRegexMatcher,
    InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollowCrawlPaginationMatcher,
    InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollowCrawlProductMatcher,
]


class InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsScrapeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsScrapeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsScrape: TypeAlias = Union[
    InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsScrapeCrawlRegexMatcher,
    InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsScrapeCrawlProductMatcher,
]


class InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControls(TypedDict, total=False):
    """Limits and filters for page discovery."""

    exclude: Iterable[InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsExclude]
    """Pages to skip entirely, even when they match `follow` or `scrape`."""

    follow: Iterable[InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsFollow]
    """Links to follow from each page. Follows all links when omitted."""

    follow_subdomains: Annotated[bool, PropertyInfo(alias="followSubdomains")]
    """Follow links to subdomains."""

    languages: Union[
        Literal["same_as_start_url"],
        List[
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
        ],
    ]
    """
    Only follow pages in these languages, or `same_as_start_url` to match the start
    page. Follows all when omitted.
    """

    max_depth: Annotated[int, PropertyInfo(alias="maxDepth")]
    """Maximum link depth, where the start page is depth `0`. No limit when omitted."""

    max_urls: Annotated[int, PropertyInfo(alias="maxUrls")]
    """Maximum number of pages to fetch, up to 100,000.

    Credits are reserved for this many pages, and unused ones are refunded.
    """

    scrape: Iterable[InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControlsScrape]
    """Pages to return in the results. Returns every page when omitted."""


class InputCrawlDataBatchUnifiedCrawlDataSourceStartURL(TypedDict, total=False):
    """Discover pages by following links from one URL."""

    type: Required[Literal["start_url"]]
    """Follow links from one URL."""

    url: Required[str]
    """Page where crawling begins. A URL without a scheme is treated as `https://`."""

    controls: InputCrawlDataBatchUnifiedCrawlDataSourceStartURLControls
    """Limits and filters for page discovery."""


class InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsExcludeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsExcludeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsExclude: TypeAlias = Union[
    InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsExcludeCrawlRegexMatcher,
    InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsExcludeCrawlProductMatcher,
]


class InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsScrapeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsScrapeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsScrape: TypeAlias = Union[
    InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsScrapeCrawlRegexMatcher,
    InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsScrapeCrawlProductMatcher,
]


class InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControls(TypedDict, total=False):
    """Limits and filters for the sitemap URLs."""

    exclude: Iterable[InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsExclude]
    """Sitemap pages to skip, even when they match `scrape`."""

    exclude_paths: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludePaths")]
    """
    Skip sitemap URLs that contain these path fragments, on top of `scrape` and
    `exclude`. `[]` keeps every URL.
    """

    max_urls: Annotated[int, PropertyInfo(alias="maxUrls")]
    """Maximum number of pages to fetch, up to 100,000.

    Credits are reserved for this many pages, and unused ones are refunded.
    """

    scrape: Iterable[InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControlsScrape]
    """Sitemap pages to return in the results. Returns every listed page when omitted."""


class InputCrawlDataBatchUnifiedCrawlDataSourceSitemap(TypedDict, total=False):
    """Scrape every page in a domain's sitemap. Links on those pages are not followed."""

    domain: Required[str]
    """Domain whose sitemap lists the pages to scrape.

    A full URL is reduced to its domain.
    """

    type: Required[Literal["sitemap"]]
    """Scrape the URLs in the domain's sitemap."""

    controls: InputCrawlDataBatchUnifiedCrawlDataSourceSitemapControls
    """Limits and filters for the sitemap URLs."""


InputCrawlDataBatchUnifiedCrawlDataSource: TypeAlias = Union[
    InputCrawlDataBatchUnifiedCrawlDataSourceStartURL, InputCrawlDataBatchUnifiedCrawlDataSourceSitemap
]


class InputCrawlDataBatchUnifiedCrawlDataChangesParams(TypedDict, total=False):
    """Options for the `changes` output. Use with `formats.changes: true`."""

    compare_by: Annotated[List[Literal["content", "etag"]], PropertyInfo(alias="compareBy")]
    """
    What counts as a change: `content` compares the page content, `etag` compares
    its `ETag` header. Any one can trigger it. `etag` falls back to `content` when
    the page has none.
    """

    diff: bool
    """
    Also return the lines added and removed since your last scrape, as
    `changes.data.diff`.
    """

    stream_id: Annotated[str, PropertyInfo(alias="streamId")]
    """Name for a separate change history.

    Scrapes are compared only with others that use the same `streamId`.
    """


class InputCrawlDataBatchUnifiedCrawlDataHighlightsParams(TypedDict, total=False):
    """Query for the `highlights` output. Required with `formats.highlights: true`."""

    query: Required[str]
    """Question or topic to find relevant passages for."""

    max_characters: Annotated[int, PropertyInfo(alias="maxCharacters")]
    """Maximum combined length of the returned passages, in characters."""


class InputCrawlDataBatchUnifiedCrawlDataImageParams(TypedDict, total=False):
    """Options for the `images` output. Use with `formats.images: true`."""

    dedupe: Literal["none", "visual"]
    """`visual` drops duplicate images and keeps the largest copy."""

    enrich: List[Literal["dimensions", "classification", "file"]]
    """
    Extra details for each image: `dimensions` adds `width` and `height`,
    `classification` says what it shows, and `file` adds a hosted `fileUrl`.
    """


class InputCrawlDataBatchUnifiedCrawlDataJsonParams(TypedDict, total=False):
    """Schema and instructions for the `json` output.

    Required with `formats.json: true`.
    """

    schema: Required[Dict[str, object]]
    """JSON Schema for the object you want back, not an example.

    Must describe a top-level object, up to 50 KB. Make fields nullable when a page
    may not state them.
    """

    instructions: str
    """Extra guidance, such as which facts to prefer."""


class InputCrawlDataBatchUnifiedCrawlDataMarkdownParams(TypedDict, total=False):
    """Options for the `markdown` output. Use with `formats.markdown: true`."""

    include_images: Annotated[bool, PropertyInfo(alias="includeImages")]
    """Include image references in the Markdown (`html-conversion` only)."""

    include_links: Annotated[bool, PropertyInfo(alias="includeLinks")]
    """Keep link URLs in the Markdown (`html-conversion` only)."""

    inline_images: Annotated[Literal["placeholder", "preserve"], PropertyInfo(alias="inlineImages")]
    """
    How to write base64 images: `placeholder` shortens them, `preserve` keeps them
    in full. Needs `includeImages` (`html-conversion` only).
    """

    source_preference: Annotated[
        List[Literal["html-conversion", "markdown-direct"]], PropertyInfo(alias="sourcePreference")
    ]
    """Where to get the Markdown, in order of preference.

    `html-conversion` converts the page; `markdown-direct` uses Markdown the site
    publishes.
    """


class InputCrawlDataBatchUnifiedCrawlDataNetworkParams(TypedDict, total=False):
    """URL patterns for the `network` output. Required with `formats.network: true`."""

    urls: Required[SequenceNotStr[str]]
    """Full-URL patterns where `*` matches any characters."""


class InputCrawlDataBatchUnifiedCrawlDataParseParamsCustomParserRulesUnionMember1(TypedDict, total=False):
    selector: Required[str]
    """CSS selector to match within the current page or parent rule."""

    output: Union[Literal["text", "html"], str, object]
    """
    What to return: `text`, `html`, an attribute such as `@href`, or nested field
    rules. Defaults to `text`.
    """

    type: Literal["item", "list"]
    """Return the first match with `item` or all matches with `list`."""


InputCrawlDataBatchUnifiedCrawlDataParseParamsCustomParserRules: TypeAlias = Union[
    str, InputCrawlDataBatchUnifiedCrawlDataParseParamsCustomParserRulesUnionMember1
]


class InputCrawlDataBatchUnifiedCrawlDataParseParamsCustomParser(TypedDict, total=False):
    rules: Required[Dict[str, InputCrawlDataBatchUnifiedCrawlDataParseParamsCustomParserRules]]
    """
    Output field names mapped to a CSS selector, such as `h1` or `a@href`, or a rule
    object. Up to 100 fields, nested up to 5 levels.
    """

    type: Literal["custom"]
    """Extract fields with custom CSS rules. The default when `type` is omitted."""


class InputCrawlDataBatchUnifiedCrawlDataParseParamsPrebuiltParser(TypedDict, total=False):
    parser: Required[
        Literal[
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
    ]
    """Prebuilt parser to run.

    Each one accepts specific URLs and returns its result in `parsed.data`.
    `emails`, `phone-numbers`, and `links` read the rendered page and respect
    content filters; the others read their source directly, independently of content
    filters and other outputs.

    - `google-maps`: Google Maps place, search, and internal data URLs. Returns
      businesses in `data.results`. A search URL returns the places Google lists for
      the search, often more than 200 in a large city; search smaller areas with
      `/@{lat},{lng},{zoom}z` URLs to reach more. Businesses that hide their address
      have `null` address fields. Results use the country set in the URL, or the US
      when none is set, and come back with English labels.
    - `google-maps-reviews`: Google Maps place, search, and `?cid=` URLs, plus
      `search.google.com/local/reviews` URLs, so the `google_maps_url` and
      `google_reviews_url` fields of `google-maps` results work as input. Returns
      the reviews of the place in `data.reviews` (`rating`, `date`, `isoDate`,
      `snippet`, `translatedSnippet`, `likes`, `user`, `media`, `response`, `link`,
      `id`, `language`, guided ratings in `details`, and `user.isLocalGuide`), plus
      the place `featureId`, `cid`, and `sort` in `data`. `sort` and `limit` set the
      order and count; `oldest` is exact. An unknown place returns no reviews.
    - `google-play`: Play Store app details URLs
      (`play.google.com/store/apps/details?id=…`). Returns one app in `data`:
      details, developer contact, ratings, price, permissions, data safety, the
      storefront country the record describes, and `is_available` (whether the app
      is offered there). Ratings are counted per storefront, so `rating`,
      `rating_count`, and `rating_histogram` are `null` where nobody rated the app.
      The language and storefront country set in the URL apply (default English and
      the US); without a storefront country, an app not offered in the US is read
      from the country of its developer. An app Google Play does not list in the
      storefront is read from the GB storefront (the US one when GB was asked for);
      with a storefront country set, it comes back under that country with
      `is_available` false and no ratings, price or chart rank.
    - `google-play-reviews`: Same URLs as `google-play`. Returns up to the 200
      newest reviews in the language set in the URL, with developer replies, in
      `data.reviews`; an app with fewer such reviews returns them all.
    - `app-store`: App Store app URLs (`apps.apple.com/us/app/…/id…`). Returns one
      app in `data`: details, developer, ratings, price, version, and screenshots.
      The country in the path sets the storefront (default `us`).
    - `app-store-reviews`: Same URLs as `app-store`. Returns up to the 500 newest
      reviews in `data.reviews`.
    - `g2-reviews`: G2 product URLs (`g2.com/products/…`), following renamed
      products. Returns the 25 most recently published reviews in `data.reviews`
      (rating, title, likes, dislikes, `problems_solved`, reviewer role, company
      size, and industry), plus `data.product`. Keeps star-rating filters from the
      URL (`filters[nps_score][]=1` to `5`) and ignores other filters, sort orders,
      and pages.
    - `instagram-profile`: Public profile URLs (`instagram.com/{username}`). Returns
      one profile in `data`: bio, links, follower and post counts, verified and
      private flags, and `latest_posts` (up to the 12 posts at the top of the
      profile, newest first). Instagram no longer shows signed-out visitors business
      details or similar accounts, so `is_business_account`,
      `is_professional_account`, `category`, and `business_address` are `null` and
      `similar_accounts` is empty. Instagram lists pinned posts first, so posts with
      `is_pinned: true` can be older. When Instagram shows only a rounded post count
      (such as 32K), `post_count` is that rounded number and `is_post_count_rounded`
      is `true`.
    - `instagram-post`: Post and reel URLs (`/p/…`, `/reel/…`). Returns one post in
      `data`: caption, hashtags, mentions, like, comment, and view counts
      (`like_count` and `view_count` are `null` when the owner hides them; a reel's
      `view_count` is its play count, which Instagram shows signed-out visitors only
      for the owner's newest reels, so it is `null` for older ones), media URLs,
      tagged users, collaborators, location, and about the top 14 comments in
      `data.comments`.
    - `instagram-feed`: Hashtag and keyword URLs (`/explore/tags/…`, `/popular/…`)
      return the top posts; location URLs (`/explore/locations/{id}/…`) return
      recent posts. Posts are in `data.posts`; keyword posts carry only the
      shortcode, owner, thumbnail, and views, plus the caption when Instagram shows
      it. All three Instagram parsers read public data without signing in, so
      private accounts return no posts and follower lists are unavailable.
    - `tiktok-profile`: Public profile URLs (`tiktok.com/@{username}`). Returns one
      profile in `data`: nickname, bio, bio link, follower, following, like, and
      video counts, verified, private, and business flags, and business category.
      Does not list videos.
    - `tiktok-video`: Video and photo post URLs (`/@{username}/video/{id}`,
      `/@{username}/photo/{id}`). Returns one post in `data`: caption, hashtags,
      mentions, author, view, like, comment, share, save, and repost counts,
      duration, thumbnail, a `video_url` that downloads without cookies,
      `image_urls` for photo posts, music, location, and ad, paid-partnership, and
      AI-generated flags.
    - `tiktok-feed`: Profile (`tiktok.com/@{username}`) and hashtag (`/tag/{name}`)
      URLs. Returns videos in the `tiktok-video` shape in `data.videos`: up to the
      latest 15 from a profile, or up to the top 30 from a hashtag. TikTok sometimes
      leaves a few videos out of a page, so fewer can come back.
    - `tiktok-comments`: Video and photo post URLs. Returns the first 20 comments in
      `data.comments`: text, `posted_at`, like and reply counts, whether the author
      liked it, and the commenter.
    - `tiktok-followers`, `tiktok-following`: Profile URLs. Return up to 30 accounts
      in `data.users`, in the `tiktok-profile` shape.
    - `tiktok-user-search`: User search URLs (`/search/user?q={query}`). Returns the
      top 10 accounts in `data.users`: `id`, `username`, `nickname`, `biography`,
      `avatar_url`, `sec_uid`, `follower_count`, `like_count`, and `is_verified`.
      The TikTok parsers accept `tiktok.com`, `www.tiktok.com`, and `m.tiktok.com`
      URLs, not short links (`vm.tiktok.com`, `vt.tiktok.com`, `tiktok.com/t/…`).
    - `reddit-post`: Post URLs (`reddit.com/r/{subreddit}/comments/{id}`,
      `reddit.com/comments/{id}`, `redd.it/{id}`). Returns the post in `data.post`:
      title, body as Markdown, type (`text`, `link`, `image`, `gallery`, or
      `video`), `link_url`, subreddit, author, flairs, score, `upvote_ratio`,
      comment and crosspost counts, NSFW, spoiler, locked, stickied, and archived
      flags, images (every gallery image in order), and video (an MP4 `url` plus an
      `hls_url` that carries the audio). `data.comments` holds the comment tree;
      each comment has `id`, `author`, `body` (Markdown), `score`, `posted_at`,
      `depth`, `parent_id`, `url`, `is_submitter`, `is_deleted`, and its `replies`.
      `limit` caps the total number of comments (default 100), filled shallowest
      first so whole conversations are kept, and `data.has_more_comments` says
      whether the thread has more. The `sort` in the URL (`best`, `top`, `new`,
      `controversial`, `old`, `qa`) orders the comments.
    - `reddit-search`: Search URLs (`reddit.com/search?q={query}`, or
      `reddit.com/r/{subreddit}/search?q={query}` to search one subreddit). With
      `type=link` or no `type`, returns posts in the `reddit-post` shape in
      `data.posts`, ordered by the `sort` in the URL (`relevance`, `hot`, `top`,
      `new`, `comments`) within its `t` time range (`hour`, `day`, `week`, `month`,
      `year`, `all`). `type=sr` returns communities in `data.communities` (name,
      title, description, sidebar, `subscriber_count`, `created_at`, type, NSFW and
      quarantine flags, language, category, icon and banner URLs, and allowed post
      types). `type=user` returns accounts in `data.users` (username,
      `display_name`, bio, `created_at`, post and comment karma, avatar and banner
      URLs, and verified, employee, moderator, premium, and NSFW flags). `limit`
      caps the number of results (default 100), in the order Reddit returns them,
      and `data.has_more` says whether Reddit has more.
    - `reddit-subreddit`: Subreddit URLs (`reddit.com/r/{subreddit}`, optionally
      followed by `/hot`, `/new`, `/top`, `/rising`, or `/controversial`, with `t`
      setting the time range of `top` and `controversial`, default `day`). Returns
      `data.subreddit` in the community shape of `reddit-search`, `data.rules`
      (`name`, `description`, `applies_to`, `violation_reason`, `created_at`), and
      `data.posts` in the `reddit-post` shape, ordered like the tab (default `hot`)
      with stickied posts flagged. `r/all` and `r/popular` return posts with `null`
      `subreddit` and `rules`. `limit` caps the posts (default 100) and
      `data.has_more` says whether Reddit has more. Private and quarantined
      subreddits return `WEBSITE_ACCESS_ERROR`.
    - `reddit-user`: Profile URLs (`reddit.com/user/{username}` or
      `reddit.com/u/{username}`, optionally followed by `/overview`, `/submitted`,
      or `/comments`, with `sort` set to `new`, `hot`, `top`, or `controversial` and
      `t` setting the time range of `top` and `controversial`, default `all`).
      Returns `data.user` (`id`, `username`, `display_name`, bio, `created_at`, post
      and comment karma, avatar and banner URLs, and verified, suspended, employee,
      moderator, premium, and NSFW flags), `data.trophies` (`name`, `description`,
      `icon_url`, `granted_at`, `url`), `data.moderated_communities` (`name`,
      `title`, `url`, `subscriber_count`, `icon_url`, `is_nsfw`), `data.posts` in
      the `reddit-post` shape, and `data.comments`, each with `id`, `author`, `body`
      (Markdown), `score`, `posted_at`, `edited_at`, `url`, `subreddit`, `parent_id`
      (`null` for a top-level comment), `is_submitter`, `is_stickied`,
      `distinguished`, `award_count`, and the post it was left on (`id`, `title`,
      `url`, `author`, `is_nsfw`). The overview tab returns both posts and comments;
      `submitted` returns `null` comments and `comments` returns `null` posts.
      `limit` caps posts and comments together (default 100) and `data.has_more`
      says whether Reddit has more. Users who hide their activity return empty
      lists, and suspended accounts return their profile with `null` posts and
      comments.
    - `yelp-search`: Yelp search URLs with `find_desc` and `find_loc`; `start` sets
      the result offset. Returns up to 20 ranked organic businesses in
      `data.businesses`, with `total` and `pagination`.
    - `yelp-reviews`: Yelp business URLs (`yelp.com/biz/{alias}`); optional `start`
      sets the offset. Returns up to 20 of the latest public reviews, always newest
      first, in `data.reviews`, with business details and `pagination.next_offset`.
      Each review has rating, full text, `updated_at`, and author (`id` from the
      reviewer profile URL, `url` linking to that profile, `name`, `location`, and
      `review_count`); owner replies and photos are not included. Unsupported sort
      and review filters are rejected; tracking parameters are ignored.
    - `tripadvisor-reviews`: Tripadvisor hotel, restaurant, and attraction review
      URLs (`tripadvisor.com/Hotel_Review-g{geo}-d{id}-Reviews-….html`, on any
      Tripadvisor country domain); `-or{N}-` in the path sets the offset. Returns 20
      reviews in `data.reviews` in the order Tripadvisor shows them, with
      `data.location` (`id`, `name`, `type`, `url`, `review_count`) and
      `pagination.next_offset`. Each review has `id`, `url`, `title`, full text,
      `rating`, `language`, `published_at`, `visit_month`, `helpful_votes`,
      `subratings`, `photo_urls`, `owner_response` (`text`, `published_at`,
      `author_name`), and `author` (`id`, `username`, `name`, `url`,
      `contribution_count`). An unknown location returns no reviews.
    - `amazon-search`: Amazon search URLs on amazon.com, amazon.ca, amazon.co.uk,
      amazon.de, or amazon.co.jp (`amazon.com/s?k={query}`); `page` sets the results
      page and the optional `zip` localizes prices, availability, and ads to a
      delivery ZIP or postal code in that marketplace. Prices come back in the
      marketplace's currency. Returns ranked results in `data.organic` and sponsored
      product ads in `data.paid`, each with `pos`, `asin`, `title`, `url`, `price`,
      `currency`, `rating`, `reviews_count`, `is_prime`, and `url_image`; paid
      results also carry Amazon's `ad_id` and `placement` (such as `sp_atf`, top of
      search). `data.ads` lists every other ad unit on the page in page order:
      Sponsored Brands banners, Sponsored Brands videos, sponsored product
      carousels, and display ads, each with `pos`, `type`, `placement`, `brand`,
      `headline`, `campaign_id`, `ad_id`, `advertiser_id`, `video_url`, and the
      advertised `products` in the result shape. Also returns `delivery_zip`,
      `ads_rendered` (`false` when the page came back without any ads; such pages
      are not billed), and `html` (the localized raw page).
    - `amazon-product`: Amazon product URLs on amazon.com, amazon.ca, amazon.co.uk,
      amazon.de, or amazon.co.jp (`amazon.com/dp/{ASIN}`); the optional `zip`
      localizes price, availability, and delivery to a delivery ZIP or postal code
      in that marketplace. Add `keywords` to the URL
      (`amazon.com/dp/{ASIN}?keywords=fish+oil`) to request the page as opened from
      a search for that keyword; in a batch, each URL can carry its own. Amazon
      often serves the page without its sponsored product carousels; set
      `includeAds` to `true` to retry for them. Returns `asin`, `title`, `brand`,
      `price`, `price_regular`, `currency`, `availability`, `in_stock`, `rating`,
      `reviews_count`, `seller`, `ships_from`, `delivery` (each with `date`,
      `price`, and `condition`), `delivery_zip`, `category`, `bullet_points`,
      `images`, `ads_rendered` (`false` when the returned page has no sponsored
      product carousels; such pages are still billed), and the desktop product page
      as `html`, whose sponsored carousels can come from a second request for the
      same product when `includeAds` is `true`. The page can omit the reviews
      section and A+ content (use `amazon-reviews` for reviews).
    - `amazon-pricing`: every seller offer for an Amazon product URL on amazon.com,
      amazon.ca, amazon.co.uk, or amazon.de (`amazon.com/dp/{ASIN}`), read from
      Amazon's all-offers panel; the optional `zip` localizes the Buy Box winner and
      delivery to a delivery ZIP or postal code in that marketplace. Prices come
      back in the marketplace's currency. Returns `asin`, `title`, `rating`,
      `reviews_count`, `url_image`, and `offers`, each with `buybox`, `price`,
      `currency`, `condition`, `seller`, `seller_id`, `fulfilled_by_amazon`,
      `ships_from`, `seller_rating`, `seller_ratings_count`,
      `seller_positive_percent`, and `delivery` (each with `date` and `price`).
    - `amazon-bestsellers`: Amazon Best Sellers and New Releases category URLs on
      amazon.com, amazon.ca, amazon.co.uk, or amazon.de
      (`amazon.com/gp/bestsellers/{category}`,
      `amazon.com/gp/new-releases/{category}`, or `.../zgbs/{category}/{node}`);
      `?pg=2` reads ranks 51 to 100, and the optional `zip` localizes prices to a
      delivery ZIP or postal code in that marketplace. Prices come back in the
      marketplace's currency. Returns `category`, `page`, and the page's 50 ranked
      `results`, each with `pos`, `asin`, `title`, `url`, `price`, `currency`,
      `rating`, `reviews_count`, and `url_image`.
    - `amazon-seller`: Amazon seller profile URLs on amazon.com, amazon.ca,
      amazon.co.uk, or amazon.de (`amazon.com/sp?seller={seller ID}`, or the
      `/gp/aag/main?seller=` links offers point to). Returns `seller_id`, `name`,
      `logo`, `storefront_url`, `rating`, `positive_percent`, `ratings_count` (last
      12 months), `ratings_breakdown` (rating counts by star for `last_30_days`,
      `last_90_days`, `last_12_months`, and `lifetime`), `about`, `business_name`,
      `business_address`, `phone`, and `recent_feedback`, each with `rating`,
      `text`, `author`, and `date`.
    - `amazon-reviews`: Amazon product URLs on amazon.com, amazon.ca, amazon.co.uk,
      or amazon.de (`amazon.com/dp/{ASIN}`); the summary and aspects come in the
      language of that marketplace. Returns `asin`, `url`, `rating`,
      `reviews_count`, `rating_distribution` (percent of ratings for `five_star`
      through `one_star`), `summary` (the "Customers say" overview), and `aspects`,
      each with `name`, `sentiment`, `summary`, `mentions`, `sentiment_mentions`,
      and `excerpts` (review quotes with `review_id` and `text`).
    - `poshmark-listing`: Poshmark listing URLs on poshmark.com or poshmark.ca
      (`poshmark.com/listing/{slug}-{listing ID}`). Returns `id`, `url`, `title`,
      `description`, `brand`, `department`, `category`, `subcategories`, `size`,
      `size_system`, `condition` (Poshmark's code, such as `nwt` or `ug`) and
      `condition_label`, `colors`, `style_tags`, `currency`, `price` (the current
      asking price, which for sold listings is the last asking price, not an
      accepted offer), `original_price`, `first_listed_price`, `price_drop_percent`,
      `status` (`available`, `sold_out`, or `not_for_sale`), `status_changed_at`,
      `sold_at`, `is_multi_item`, `quantity_available`, `quantity_sold`,
      `like_count`, `comment_count`, `share_count`, `has_offer`, `created_at`,
      `first_published_at`, `updated_at`, `images`, and `seller` (`username`,
      `display_handle`).
    - `poshmark-search`: Poshmark search URLs on poshmark.com or poshmark.ca
      (`poshmark.com/search?query={terms}`). Reads `query`, `availability`
      (`available` or `sold_out`), `sort_by` (such as `added_desc`, `price_asc`, or
      `price_desc`), and `brand`; other filters are ignored. Returns `query`,
      `total_count`, up to 48 `listings` with the same fields as `poshmark-listing`
      except `price_drop_percent`, and `next_page_url` for the next page.
    - `shopgoodwill-item`: ShopGoodwill item URLs
      (`shopgoodwill.com/item/{item ID}`), open or ended. Returns `id`, `url`,
      `title`, `description_html`, `category_id`, `category_path`, `seller` (`id`,
      `name`, `city`, `state`), `status` (`active`, `sold`, or `ended_unsold`),
      `is_auction`, `current_price`, `sold_price` (the winning bid or Buy Now price,
      `null` unless sold), `starting_price`, `buy_now_price`, `minimum_bid`,
      `bid_increment`, `bid_count`, `has_reserve`, `is_reserve_met`, `quantity`,
      `start_time` and `end_time` (Pacific time without an offset), `shipping_price`
      (`null` when ShopGoodwill quotes shipping from the buyer's ZIP code at
      checkout, or for pickup-only items), `handling_price`, `is_pickup_only`,
      `images`, and `bids` (`amount`, `time`, `is_buy_now`, `is_winning`; bidder
      names are left out).
    - `shopgoodwill-search`: ShopGoodwill search URLs as the site builds them
      (`shopgoodwill.com/categories/listing?st={terms}`), with the same query keys,
      for example `sca=true` and `cadb={days}` for auctions closed in the last days,
      `col` and `desc` for sorting, `p` and `ps` for paging. Returns `total_count`,
      `page`, up to `ps` (default 40) `items` with `id`, `url`, `title`, `category`,
      `category_path`, `current_price`, `buy_now_price`, `bid_count`, `has_ended`,
      `start_time`, `end_time`, `shipping_price` (`null` when quoted at checkout;
      pickup-only items can show a nominal price), `image`, and `seller_id`, and
      `next_page_url`. Whether a closed auction sold is only in `shopgoodwill-item`.
    - `goat-product`: GOAT product URLs (`goat.com/sneakers/{slug}` or
      `goat.com/apparel/{slug}`, optionally with a locale such as `/en-us/`).
      Returns `id`, `slug`, `url`, `name`, `brand`, `sku`, `colorway`, `color`,
      `nickname`, `designer`, `silhouette`, `gender`, `category`, `product_type`,
      `taxonomy`, `retail_price`, `release_date`, `story`, `size_unit`, `status`,
      `images`, `currency` (`USD`), and `offers`, one per size, shoe condition
      (`new_no_defects`, `new_with_defects`, or `used`) and box condition, each with
      `size`, `shoe_condition`, `box_condition`, `lowest_price`,
      `instant_ship_lowest_price`, `last_sold_price`, and `stock_status`. Prices are
      US prices in dollars, `null` when there is none.
    - `goat-search`: GOAT search URLs (`goat.com/search?query={terms}`, optionally
      with `page`). Returns `query`, `total_count`, `page`, up to 48 `products` with
      `id`, `slug`, `url`, `title`, `brand`, `image`, `retail_price`,
      `lowest_price`, `instant_ship_lowest_price`, `is_under_retail`, `in_stock`,
      `release_date`, `category`, `product_type`, `silhouette`, and `gender`, and
      `next_page_url`.
    - `stockx-product`: StockX product URLs (`stockx.com/{slug}`, optionally with a
      locale such as `/en-gb/`). Returns `id`, `slug`, `url`, `title`, `brand`,
      `model`, `category`, `gender`, `condition`, `style_id`, `colorway`,
      `retail_price`, `release_date`, `description`, `image`, `images_360`,
      `currency` (`USD`), `market` for the whole product and `variants` for each
      size (`id`, `size`), each with `lowest_ask`, `highest_bid`, `ask_count`,
      `bid_count`, `last_sale`, and `last_sale_change_percent`, and `recent_sales`,
      the last 50 sales with `amount`, `size`, `sold_at`, and `order_type`. Prices
      are US market prices in dollars.
    - `stockx-search`: StockX search URLs (`stockx.com/search?s={terms}`, optionally
      with `page`). Returns `query`, `total_count` (StockX stops at 1,000), `page`,
      up to 40 `products` with `id`, `slug`, `url`, `title`, `brand`, `category`,
      `image`, `release_date`, `lowest_ask`, `highest_bid`, `last_sale`,
      `sales_last_72_hours`, `sales_last_90_days`, `annual_average_price`,
      `annual_volatility`, and `annual_price_premium`, and `next_page_url`.
    - `farfetch-product`: Farfetch product URLs
      (`farfetch.com/shopping/{department}/{slug}-item-{product ID}.aspx`,
      optionally with a locale such as `/uk/`). Returns `id`, `url`, `status`
      (`online`, or `offline` or `obsolete` for products Farfetch no longer sells,
      which come back with no other data), `brand`, `name`, `gender`, `images`,
      `currency` (`USD`), `lowest_price` (the lowest in-stock price, `null` when
      sold out), and `offers`, one per in-stock size, each with `size`,
      `full_price`, `final_price`, `price_type` (`FULL` or `SALE`), `quantity`,
      `merchant` (`id`, `name`), and `stock_type` (`INTERNATIONAL` or `LOCAL`).
      Prices are US prices in dollars whatever the URL's locale.
    - `farfetch-search`: Farfetch search URLs
      (`farfetch.com/shopping/{women, men or kids}/search/items.aspx?q={terms}`,
      optionally with `page`); other filters and sorting are ignored. Returns
      `query`, `department`, `total_count`, `page`, up to 90 `products` with `id`,
      `url`, `brand`, `name`, `image`, `currency`, `full_price`, `final_price`,
      `price_type`, and `stock_quantity`, and `next_page_url`.
    - `ebay-listing`: eBay item URLs (`ebay.com/itm/{item ID}`, on an
      English-language eBay site: com, co.uk, com.au, ca, ie, com.sg, com.my, com.hk
      or ph; optionally with `?var={variation ID}`). Returns one listing in `data`,
      read from the item page and the seller description: `external_id`,
      `listing_type` (`active`, `sold`, or `ended`), `ended_reason` (`sold`,
      `ended_unsold`, or `out_of_stock`), `buying_format` (`auction`, `best_offer`,
      or `fixed_price`), best-offer flags, `price_native` and `currency` in the
      listing currency (`price_converted_native` when eBay converts it), list price
      and discount, bid count, reserve, auction end, `ended_at` and `sold_at`,
      shipping cost, service, item location and import charges, quantity sold and
      available, watchers, views, and carts in `demand`, `title`, `subtitle`,
      `description` (plain text, up to 8,000 characters), `brand`, condition
      (`condition_raw`, `condition_id`, `condition_notes`), Authenticity Guarantee
      and Top Rated Plus flags, returns, product rating, category id and path,
      `identifiers` and `specs` from the item specifics, variations with
      per-variation price and stock, `seller` (handle, store, feedback, member
      since, items sold), and up to 24 photos in `image_urls` and `media`. Fields
      eBay does not show for a listing are `null` or empty.
    - `ebay-search`: eBay search URLs (`ebay.com/sch/i.html?_nkw={terms}`, on the
      same eBay sites as `ebay-listing`), with the filters, sort, page size (`_ipg`)
      and page (`_pgn`) set in the URL. Returns `query_context` (`query`,
      `effective_query`, `query_rewritten`, `category_id`, `applied_filters`,
      `pagination` with `total_results_est` and `next_page_url`, and `facets`:
      categories, conditions and brands with counts, and price buckets) and `items`,
      the results matching the whole query in page order, in the `ebay-listing`
      shape plus `serp_position`, `is_sponsored`, and `extensions` (the badge
      strings on the result card). Fields a result card does not show are `null` or
      empty. eBay sends searches for sold or completed listings (`LH_Sold=1` or
      `LH_Complete=1`) to its sign-in page; those return `WEBSITE_BLOCKED`, while a
      search with no results returns empty `items`.
    - `emails`: Any page. Returns its email addresses in `data.emails`
      (`[{ email }]`), read from `mailto:` links, Cloudflare-protected addresses,
      and visible text.
    - `phone-numbers`: Any page. Returns its valid phone numbers in E.164 format in
      `data.phone_numbers` (`[{ phone }]`), read from `tel:` links and visible text.
      Numbers without a country code are read for the country of the site TLD (US by
      default).
    - `links`: Any page. Returns its unique HTTP and HTTPS links as absolute URLs in
      `data.links` (`[{ url, text }]`). `text` falls back to `aria-label` or image
      alt text and is `null` when a link has none.
    """

    type: Required[Literal["prebuilt"]]
    """Use a prebuilt parser instead of custom rules."""

    include_ads: Annotated[bool, PropertyInfo(alias="includeAds")]
    """
    Set to `true` to retry `amazon-product` pages that come back without sponsored
    product carousels, which can add up to 40 seconds. Defaults to `false`. Only
    this parser accepts it.
    """

    limit: int
    """Maximum number of reviews, comments, or posts to return.

    Defaults to 100. Works with `google-maps-reviews` and the Reddit parsers.
    """

    sort: Literal["newest", "oldest", "relevant", "highest", "lowest"]
    """
    Order of reviews for `google-maps-reviews`: `newest` (default), `oldest`,
    `relevant`, `highest`, or `lowest`. Only this parser accepts it.
    """

    zip: str
    """
    Delivery ZIP or postal code that `amazon-search`, `amazon-product`,
    `amazon-pricing`, and `amazon-bestsellers` localize prices, availability,
    delivery, offers, and ads to, in the format of the URL's marketplace (for
    example `10001`, `M5V 2T6`, `SW1A 1AA`, or `10115`). Without it, amazon.com
    picks a location from the exit IP and the other marketplaces deliver to their
    capital (`M5V 2T6`, `EC1A 1BB`, `10115`). Only these parsers accept it.
    """


InputCrawlDataBatchUnifiedCrawlDataParseParams: TypeAlias = Union[
    InputCrawlDataBatchUnifiedCrawlDataParseParamsCustomParser,
    InputCrawlDataBatchUnifiedCrawlDataParseParamsPrebuiltParser,
]


class InputCrawlDataBatchUnifiedCrawlDataProductParams(TypedDict, total=False):
    """Options for the `product` output. Use with `formats.product: true`."""

    dedupe_images: Annotated[bool, PropertyInfo(alias="dedupeImages")]
    """Drop duplicate product images and keep the largest copy."""

    use_ai_fallback: Annotated[bool, PropertyInfo(alias="useAIFallback")]
    """Ignored. The AI fallback runs automatically."""


class InputCrawlDataBatchUnifiedCrawlDataScreenshotParamsAreaElement(TypedDict, total=False):
    selector: Required[str]
    """CSS selector matching exactly one visible element."""


class InputCrawlDataBatchUnifiedCrawlDataScreenshotParamsAreaRectangle(TypedDict, total=False):
    """Rectangle to capture, in pixels from the document origin."""

    height: Required[int]
    """Height of the capture in pixels."""

    width: Required[int]
    """Width of the capture in pixels."""

    x: Required[int]
    """Left edge of the capture, in pixels from the document origin."""

    y: Required[int]
    """Top edge of the capture, in pixels from the document origin."""


InputCrawlDataBatchUnifiedCrawlDataScreenshotParamsArea: TypeAlias = Union[
    Literal["viewport", "fullPage"],
    InputCrawlDataBatchUnifiedCrawlDataScreenshotParamsAreaElement,
    InputCrawlDataBatchUnifiedCrawlDataScreenshotParamsAreaRectangle,
]


class InputCrawlDataBatchUnifiedCrawlDataScreenshotParams(TypedDict, total=False):
    """Options for the `screenshot` output. Use with `formats.screenshot: true`."""

    area: InputCrawlDataBatchUnifiedCrawlDataScreenshotParamsArea
    """What to capture: `viewport`, `fullPage`, one element, or a rectangle.

    Up to 40 megapixels.
    """

    format: Literal["png", "jpeg", "webp"]
    """Image format for the screenshot."""


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionPerform(TypedDict, total=False):
    action: Required[str]
    """One browser instruction, such as clicking a button or entering text."""

    type: Required[Literal["perform"]]
    """Follow a plain-language instruction."""


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionScroll(TypedDict, total=False):
    type: Required[Literal["scroll"]]
    """Scroll the page or a container."""

    amount: Union[int, Literal["viewport", "max"]]
    """
    Distance per scroll step: a number of pixels, one `viewport`, or `max` to reach
    the end.
    """

    direction: Literal["down", "up", "left", "right"]
    """Direction to scroll."""

    max_scrolls: Annotated[int, PropertyInfo(alias="maxScrolls")]
    """Maximum number of scroll steps for this action."""

    selector: str
    """CSS selector of the container to scroll. Omit to scroll the page."""


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionWait(TypedDict, total=False):
    milliseconds: Required[int]
    """How long to pause before the next action, in milliseconds."""

    type: Required[Literal["wait"]]
    """Pause for a fixed time."""


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionWaitFor(TypedDict, total=False):
    selector: Required[str]
    """CSS selector to wait for before continuing."""

    type: Required[Literal["waitFor"]]
    """Wait for an element matching `selector`."""


InputCrawlDataBatchUnifiedCrawlDataSharedParamsAction: TypeAlias = Union[
    InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionPerform,
    InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionScroll,
    InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionWait,
    InputCrawlDataBatchUnifiedCrawlDataSharedParamsActionWaitFor,
]


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsCustomProxy(TypedDict, total=False):
    """Your own HTTP proxy.

    The page is fetched only through it, uncached. Can't be combined with `country`, `profile`, `productParams.dedupeImages`, or prebuilt parsers other than `emails`, `phone-numbers`, and `links`.
    """

    host: Required[str]
    """Public hostname or IPv4 address of the proxy, without protocol or port."""

    port: Required[int]
    """Port the proxy listens on, from 1 to 65535."""

    password: str
    """Password for proxy authentication, if it needs one."""

    username: str
    """Username for proxy authentication, if it needs one."""


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsParsersPdf(TypedDict, total=False):
    """Page range, OCR, and page markers for PDFs."""

    end_page: Annotated[int, PropertyInfo(alias="endPage")]
    """Last page to parse. Defaults to the end of the document."""

    include_numbered_pages: Annotated[bool, PropertyInfo(alias="includeNumberedPages")]
    """
    Start each PDF page with a `<!-- page N -->` marker, where `N` is the original
    page number. Skips the cache.
    """

    ocr: Literal["off", "auto"]
    """`auto` reads scanned pages with OCR. Adds 1 credit per page read."""

    start_page: Annotated[int, PropertyInfo(alias="startPage")]
    """First page to parse, starting at 1."""


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsParsers(TypedDict, total=False):
    """Options for parsing documents such as PDFs."""

    pdf: InputCrawlDataBatchUnifiedCrawlDataSharedParamsParsersPdf
    """Page range, OCR, and page markers for PDFs."""


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsProfileExisting(TypedDict, total=False):
    profile_id: Required[Annotated[str, PropertyInfo(alias="profileId")]]
    """ID of the browser profile, from `profile.id` in an earlier scrape response."""

    type: Required[Literal["existing"]]
    """Reuse a saved browser profile."""


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsProfileNew(TypedDict, total=False):
    identifier: Required[str]
    """Username or email address for the website."""

    password: Required[str]
    """Password for the website. Used to sign in and never stored."""

    type: Required[Literal["new"]]
    """Sign in and save a new browser profile."""

    description: str
    """Label for the profile, shown by `GET /org/browser/profiles`."""


InputCrawlDataBatchUnifiedCrawlDataSharedParamsProfile: TypeAlias = Union[
    InputCrawlDataBatchUnifiedCrawlDataSharedParamsProfileExisting,
    InputCrawlDataBatchUnifiedCrawlDataSharedParamsProfileNew,
]


class InputCrawlDataBatchUnifiedCrawlDataSharedParamsViewport(TypedDict, total=False):
    """Browser window size in pixels.

    Defaults to 1920 × 1080. If you set only one side, `width` defaults to 1440 and `height` to 900.
    """

    height: int
    """Browser viewport height in pixels."""

    width: int
    """Browser viewport width in pixels."""


class InputCrawlDataBatchUnifiedCrawlDataSharedParams(TypedDict, total=False):
    """Browser and content settings for every output."""

    actions: Iterable[InputCrawlDataBatchUnifiedCrawlDataSharedParamsAction]
    """Browser steps to run, in order, before capture.

    Requires pay as you go or a subscription. Skips the cache. On synchronous
    scrapes, returning requested HTML, a screenshot, or both after a failed or
    skipped step incurs a single 2-credit base charge. Normal burst pricing and
    exemptions apply.
    """

    country: str
    """Country to scrape from, as an ISO 3166-1 alpha-2 code such as `US`."""

    custom_proxy: Annotated[
        InputCrawlDataBatchUnifiedCrawlDataSharedParamsCustomProxy, PropertyInfo(alias="customProxy")
    ]
    """Your own HTTP proxy.

    The page is fetched only through it, uncached. Can't be combined with `country`,
    `profile`, `productParams.dedupeImages`, or prebuilt parsers other than
    `emails`, `phone-numbers`, and `links`.
    """

    dismiss_cookies: Annotated[bool, PropertyInfo(alias="dismissCookies")]
    """Accept cookie banners before actions and capture."""

    dismiss_popups: Annotated[bool, PropertyInfo(alias="dismissPopups")]
    """Close other popups before actions and capture."""

    exclude_selectors: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludeSelectors")]
    """Remove elements matching these CSS selectors. Overrides `includeSelectors`."""

    headers: Dict[str, str]
    """HTTP headers to send to the site. Skips the cache."""

    include_frames: Annotated[Union[bool, Literal["auto"]], PropertyInfo(alias="includeFrames")]
    """Which iframes to include in HTML and text outputs.

    `auto` includes the ones that hold page content and skips ads and widgets.
    `true` includes every iframe; `false` includes none.
    """

    include_selectors: Annotated[SequenceNotStr[str], PropertyInfo(alias="includeSelectors")]
    """Keep only elements matching these CSS selectors."""

    main_content_only: Annotated[bool, PropertyInfo(alias="mainContentOnly")]
    """Keep only the main content, without navigation, headers, footers, or sidebars.

    Does not affect `screenshot`, `bytes`, or `product`.
    """

    parsers: InputCrawlDataBatchUnifiedCrawlDataSharedParamsParsers
    """Options for parsing documents such as PDFs."""

    profile: InputCrawlDataBatchUnifiedCrawlDataSharedParamsProfile
    """Scrape as a signed-in user.

    Create a profile with `type: "new"` and your credentials, then reuse it with
    `type: "existing"`. Requires an HTTPS URL and either pay as you go or a
    subscription. Can't be combined with ZDR, custom headers, `formats.bytes`, or
    prebuilt parsers other than `emails`, `phone-numbers`, and `links`.
    """

    settle_animations: Annotated[bool, PropertyInfo(alias="settleAnimations")]
    """Let CSS animations finish before capture. Defaults to `true` for screenshots."""

    theme: Literal["light", "dark"]
    """View the page in light or dark mode."""

    viewport: InputCrawlDataBatchUnifiedCrawlDataSharedParamsViewport
    """Browser window size in pixels.

    Defaults to 1920 × 1080. If you set only one side, `width` defaults to 1440 and
    `height` to 900.
    """

    wait_for: Annotated[Union[int, str], PropertyInfo(alias="waitFor")]
    """Time to wait before capture, in milliseconds, or a CSS selector to wait for.

    Defaults to 500 ms, or 2000 ms when `includeFrames` is `true` or the URL ends in
    `.xml`.
    """


class InputCrawlDataBatchUnifiedCrawlDataTimeoutOpts(TypedDict, total=False):
    """
    Time limit for each page, with the same behavior and defaults as in `POST /web/scrape`.
    """

    milliseconds: Required[int]
    """Time limit in milliseconds."""

    behavior: Literal["fail", "return-partial"]
    """`fail` returns 408 at the deadline.

    `return-partial` returns whatever finished in time. `return-partial` requires at
    least 5000 ms. On `POST /web/scrape`, a single late output fails with
    `REQUEST_TIMEOUT` inside a 200 response either way.
    """


class InputCrawlDataBatchUnifiedCrawlData(TypedDict, total=False):
    """
    The same formats and options as `POST /web/scrape`, with `source` in place of `url`. Options apply to every page.
    """

    formats: Required[InputCrawlDataBatchUnifiedCrawlDataFormats]
    """Outputs to return. Turn on as many as you need in one request."""

    source: Required[InputCrawlDataBatchUnifiedCrawlDataSource]
    """How to find pages to crawl."""

    changes_params: Annotated[InputCrawlDataBatchUnifiedCrawlDataChangesParams, PropertyInfo(alias="changesParams")]
    """Options for the `changes` output. Use with `formats.changes: true`."""

    highlights_params: Annotated[
        InputCrawlDataBatchUnifiedCrawlDataHighlightsParams, PropertyInfo(alias="highlightsParams")
    ]
    """Query for the `highlights` output. Required with `formats.highlights: true`."""

    image_params: Annotated[InputCrawlDataBatchUnifiedCrawlDataImageParams, PropertyInfo(alias="imageParams")]
    """Options for the `images` output. Use with `formats.images: true`."""

    json_params: Annotated[InputCrawlDataBatchUnifiedCrawlDataJsonParams, PropertyInfo(alias="jsonParams")]
    """Schema and instructions for the `json` output.

    Required with `formats.json: true`.
    """

    markdown_params: Annotated[InputCrawlDataBatchUnifiedCrawlDataMarkdownParams, PropertyInfo(alias="markdownParams")]
    """Options for the `markdown` output. Use with `formats.markdown: true`."""

    max_age_ms: Annotated[int, PropertyInfo(alias="maxAgeMs")]
    """Maximum age of a cached result, in milliseconds.

    `0` always fetches fresh. Defaults to 3 days.
    """

    network_params: Annotated[InputCrawlDataBatchUnifiedCrawlDataNetworkParams, PropertyInfo(alias="networkParams")]
    """URL patterns for the `network` output. Required with `formats.network: true`."""

    parse_params: Annotated[InputCrawlDataBatchUnifiedCrawlDataParseParams, PropertyInfo(alias="parseParams")]
    """Your own CSS rules or a prebuilt parser, for the `parsed` output.

    Required with `formats.parse: true`.
    """

    product_params: Annotated[InputCrawlDataBatchUnifiedCrawlDataProductParams, PropertyInfo(alias="productParams")]
    """Options for the `product` output. Use with `formats.product: true`."""

    screenshot_params: Annotated[
        InputCrawlDataBatchUnifiedCrawlDataScreenshotParams, PropertyInfo(alias="screenshotParams")
    ]
    """Options for the `screenshot` output. Use with `formats.screenshot: true`."""

    shared_params: Annotated[InputCrawlDataBatchUnifiedCrawlDataSharedParams, PropertyInfo(alias="sharedParams")]
    """Browser and content settings for every output."""

    tags: SequenceNotStr[str]
    """Labels for this request.

    Filter usage and logs by them in the dashboard or with `GET /org/logs`.
    """

    timeout_opts: Annotated[InputCrawlDataBatchUnifiedCrawlDataTimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """
    Time limit for each page, with the same behavior and defaults as in
    `POST /web/scrape`.
    """

    zdr: Literal["disabled"]
    """Not available for batches, because batches store their results.

    `enabled` returns `ZDR_NOT_SUPPORTED`.
    """


class InputCrawlDataMarkdownSourceStartURLControlsExcludeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataMarkdownSourceStartURLControlsExcludeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataMarkdownSourceStartURLControlsExclude: TypeAlias = Union[
    InputCrawlDataMarkdownSourceStartURLControlsExcludeCrawlRegexMatcher,
    InputCrawlDataMarkdownSourceStartURLControlsExcludeCrawlProductMatcher,
]


class InputCrawlDataMarkdownSourceStartURLControlsFollowCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataMarkdownSourceStartURLControlsFollowCrawlPaginationMatcher(TypedDict, total=False):
    """More pages of a paginated list, such as page 2 of a catalog."""

    kind: Required[Literal["pagination"]]
    """Match the further pages of a paginated list."""


class InputCrawlDataMarkdownSourceStartURLControlsFollowCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataMarkdownSourceStartURLControlsFollow: TypeAlias = Union[
    InputCrawlDataMarkdownSourceStartURLControlsFollowCrawlRegexMatcher,
    InputCrawlDataMarkdownSourceStartURLControlsFollowCrawlPaginationMatcher,
    InputCrawlDataMarkdownSourceStartURLControlsFollowCrawlProductMatcher,
]


class InputCrawlDataMarkdownSourceStartURLControlsScrapeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataMarkdownSourceStartURLControlsScrapeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataMarkdownSourceStartURLControlsScrape: TypeAlias = Union[
    InputCrawlDataMarkdownSourceStartURLControlsScrapeCrawlRegexMatcher,
    InputCrawlDataMarkdownSourceStartURLControlsScrapeCrawlProductMatcher,
]


class InputCrawlDataMarkdownSourceStartURLControls(TypedDict, total=False):
    """Limits and filters for page discovery."""

    exclude: Iterable[InputCrawlDataMarkdownSourceStartURLControlsExclude]
    """Pages to skip entirely, even when they match `follow` or `scrape`."""

    follow: Iterable[InputCrawlDataMarkdownSourceStartURLControlsFollow]
    """Links to follow from each page. Follows all links when omitted."""

    follow_subdomains: Annotated[bool, PropertyInfo(alias="followSubdomains")]
    """Follow links to subdomains."""

    languages: Union[
        Literal["same_as_start_url"],
        List[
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
        ],
    ]
    """
    Only follow pages in these languages, or `same_as_start_url` to match the start
    page. Follows all when omitted.
    """

    max_depth: Annotated[int, PropertyInfo(alias="maxDepth")]
    """Maximum link depth, where the start page is depth `0`. No limit when omitted."""

    max_urls: Annotated[int, PropertyInfo(alias="maxUrls")]
    """Maximum number of pages to fetch, up to 100,000.

    Credits are reserved for this many pages, and unused ones are refunded.
    """

    scrape: Iterable[InputCrawlDataMarkdownSourceStartURLControlsScrape]
    """Pages to return in the results. Returns every page when omitted."""


class InputCrawlDataMarkdownSourceStartURL(TypedDict, total=False):
    """Discover pages by following links from one URL."""

    type: Required[Literal["start_url"]]
    """Follow links from one URL."""

    url: Required[str]
    """Page where crawling begins. A URL without a scheme is treated as `https://`."""

    controls: InputCrawlDataMarkdownSourceStartURLControls
    """Limits and filters for page discovery."""


class InputCrawlDataMarkdownSourceSitemapControlsExcludeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataMarkdownSourceSitemapControlsExcludeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataMarkdownSourceSitemapControlsExclude: TypeAlias = Union[
    InputCrawlDataMarkdownSourceSitemapControlsExcludeCrawlRegexMatcher,
    InputCrawlDataMarkdownSourceSitemapControlsExcludeCrawlProductMatcher,
]


class InputCrawlDataMarkdownSourceSitemapControlsScrapeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataMarkdownSourceSitemapControlsScrapeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataMarkdownSourceSitemapControlsScrape: TypeAlias = Union[
    InputCrawlDataMarkdownSourceSitemapControlsScrapeCrawlRegexMatcher,
    InputCrawlDataMarkdownSourceSitemapControlsScrapeCrawlProductMatcher,
]


class InputCrawlDataMarkdownSourceSitemapControls(TypedDict, total=False):
    """Limits and filters for the sitemap URLs."""

    exclude: Iterable[InputCrawlDataMarkdownSourceSitemapControlsExclude]
    """Sitemap pages to skip, even when they match `scrape`."""

    exclude_paths: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludePaths")]
    """
    Skip sitemap URLs that contain these path fragments, on top of `scrape` and
    `exclude`. `[]` keeps every URL.
    """

    max_urls: Annotated[int, PropertyInfo(alias="maxUrls")]
    """Maximum number of pages to fetch, up to 100,000.

    Credits are reserved for this many pages, and unused ones are refunded.
    """

    scrape: Iterable[InputCrawlDataMarkdownSourceSitemapControlsScrape]
    """Sitemap pages to return in the results. Returns every listed page when omitted."""


class InputCrawlDataMarkdownSourceSitemap(TypedDict, total=False):
    """Scrape every page in a domain's sitemap. Links on those pages are not followed."""

    domain: Required[str]
    """Domain whose sitemap lists the pages to scrape.

    A full URL is reduced to its domain.
    """

    type: Required[Literal["sitemap"]]
    """Scrape the URLs in the domain's sitemap."""

    controls: InputCrawlDataMarkdownSourceSitemapControls
    """Limits and filters for the sitemap URLs."""


InputCrawlDataMarkdownSource: TypeAlias = Union[
    InputCrawlDataMarkdownSourceStartURL, InputCrawlDataMarkdownSourceSitemap
]


class InputCrawlDataMarkdownOptionsPdf(TypedDict, total=False):
    """Whether to parse PDFs and which pages to read."""

    end: int
    """Last page to parse. Defaults to the end of the document."""

    ocr: bool
    """Read scanned PDF pages with OCR. Pages that already have text are kept as is."""

    should_parse: Annotated[bool, PropertyInfo(alias="shouldParse")]
    """Parse PDF URLs. When false, PDFs fail with `PDF_SKIPPED`."""

    start: int
    """First page to parse, starting at 1."""


class InputCrawlDataMarkdownOptions(TypedDict, total=False):
    """Options for Markdown output."""

    country: Literal[
        "ad",
        "ae",
        "af",
        "ag",
        "ai",
        "al",
        "am",
        "ao",
        "ar",
        "at",
        "au",
        "aw",
        "az",
        "ba",
        "bb",
        "bd",
        "be",
        "bf",
        "bg",
        "bh",
        "bi",
        "bj",
        "bm",
        "bn",
        "bo",
        "bq",
        "br",
        "bs",
        "bw",
        "by",
        "bz",
        "ca",
        "cd",
        "cf",
        "cg",
        "ch",
        "ci",
        "cl",
        "cm",
        "cn",
        "co",
        "cr",
        "cv",
        "cw",
        "cy",
        "cz",
        "de",
        "dj",
        "dk",
        "dm",
        "do",
        "dz",
        "ec",
        "ee",
        "eg",
        "es",
        "et",
        "fi",
        "fj",
        "fr",
        "ga",
        "gb",
        "gd",
        "ge",
        "gf",
        "gg",
        "gh",
        "gm",
        "gn",
        "gp",
        "gq",
        "gr",
        "gt",
        "gu",
        "gw",
        "gy",
        "hk",
        "hn",
        "hr",
        "ht",
        "hu",
        "id",
        "ie",
        "il",
        "im",
        "in",
        "iq",
        "ir",
        "is",
        "it",
        "je",
        "jm",
        "jo",
        "jp",
        "ke",
        "kg",
        "kh",
        "kn",
        "kr",
        "kw",
        "ky",
        "kz",
        "la",
        "lb",
        "lc",
        "lk",
        "lr",
        "ls",
        "lt",
        "lu",
        "lv",
        "ly",
        "ma",
        "mc",
        "md",
        "me",
        "mf",
        "mg",
        "mk",
        "ml",
        "mm",
        "mn",
        "mo",
        "mq",
        "mr",
        "mt",
        "mu",
        "mv",
        "mw",
        "mx",
        "my",
        "mz",
        "na",
        "nc",
        "ne",
        "ng",
        "ni",
        "nl",
        "no",
        "np",
        "nz",
        "om",
        "pa",
        "pe",
        "pf",
        "pg",
        "ph",
        "pk",
        "pl",
        "pr",
        "ps",
        "pt",
        "py",
        "qa",
        "re",
        "ro",
        "rs",
        "ru",
        "rw",
        "sa",
        "sc",
        "sd",
        "se",
        "sg",
        "si",
        "sk",
        "sl",
        "sm",
        "sn",
        "so",
        "sr",
        "ss",
        "st",
        "sv",
        "sx",
        "sy",
        "sz",
        "tc",
        "td",
        "tg",
        "th",
        "tj",
        "tl",
        "tm",
        "tn",
        "tr",
        "tt",
        "tw",
        "tz",
        "ua",
        "ug",
        "us",
        "uy",
        "uz",
        "vc",
        "ve",
        "vg",
        "vi",
        "vn",
        "ye",
        "yt",
        "za",
        "zm",
        "zw",
    ]
    """Country to fetch from, as an ISO 3166-1 alpha-2 code."""

    exclude_selectors: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="excludeSelectors")]
    """Remove elements matching these CSS selectors.

    Applied after `includeSelectors`, so an element matching both is removed.
    """

    include_html: Annotated[bool, PropertyInfo(alias="includeHTML")]
    """Also return each page's HTML in `html`."""

    include_images: Annotated[bool, PropertyInfo(alias="includeImages")]
    """Include image references in the Markdown (`html-conversion` only)."""

    include_links: Annotated[bool, PropertyInfo(alias="includeLinks")]
    """Include links in the Markdown (`html-conversion` only)."""

    include_selectors: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="includeSelectors")]
    """Keep only elements matching these CSS selectors.

    Filtered pages ignore `maxAgeMs`.
    """

    max_age_ms: Annotated[Optional[int], PropertyInfo(alias="maxAgeMs")]
    """Maximum cache age in milliseconds.

    Defaults to 3 days (259200000 ms). Maximum: 1 year (31536000000 ms). `0` fetches
    fresh.
    """

    pdf: InputCrawlDataMarkdownOptionsPdf
    """Whether to parse PDFs and which pages to read."""

    settle_animations: Annotated[bool, PropertyInfo(alias="settleAnimations")]
    """Wait for CSS animations to finish before extracting, on browser-rendered pages."""

    shorten_base64_images: Annotated[bool, PropertyInfo(alias="shortenBase64Images")]
    """Shorten inline base64 image data (`html-conversion` only)."""

    source_preference: Annotated[
        List[Literal["html-conversion", "markdown-direct"]], PropertyInfo(alias="sourcePreference")
    ]
    """Where to get the Markdown, in order of preference.

    `html-conversion` converts the page; `markdown-direct` uses Markdown the site
    publishes.
    """

    use_main_content_only: Annotated[bool, PropertyInfo(alias="useMainContentOnly")]
    """Return the main content without navigation or footers."""

    wait_for_ms: Annotated[int, PropertyInfo(alias="waitForMs")]
    """How long to wait after initial page load, in milliseconds. `0` waits 500 ms."""


class InputCrawlDataMarkdown(TypedDict, total=False):
    """Crawl pages and return Markdown."""

    format: Required[Literal["markdown"]]
    """Return page content as Markdown."""

    source: Required[InputCrawlDataMarkdownSource]
    """How to find pages to crawl."""

    options: InputCrawlDataMarkdownOptions
    """Options for Markdown output."""


class InputCrawlDataHTMLSourceStartURLControlsExcludeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataHTMLSourceStartURLControlsExcludeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataHTMLSourceStartURLControlsExclude: TypeAlias = Union[
    InputCrawlDataHTMLSourceStartURLControlsExcludeCrawlRegexMatcher,
    InputCrawlDataHTMLSourceStartURLControlsExcludeCrawlProductMatcher,
]


class InputCrawlDataHTMLSourceStartURLControlsFollowCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataHTMLSourceStartURLControlsFollowCrawlPaginationMatcher(TypedDict, total=False):
    """More pages of a paginated list, such as page 2 of a catalog."""

    kind: Required[Literal["pagination"]]
    """Match the further pages of a paginated list."""


class InputCrawlDataHTMLSourceStartURLControlsFollowCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataHTMLSourceStartURLControlsFollow: TypeAlias = Union[
    InputCrawlDataHTMLSourceStartURLControlsFollowCrawlRegexMatcher,
    InputCrawlDataHTMLSourceStartURLControlsFollowCrawlPaginationMatcher,
    InputCrawlDataHTMLSourceStartURLControlsFollowCrawlProductMatcher,
]


class InputCrawlDataHTMLSourceStartURLControlsScrapeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataHTMLSourceStartURLControlsScrapeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataHTMLSourceStartURLControlsScrape: TypeAlias = Union[
    InputCrawlDataHTMLSourceStartURLControlsScrapeCrawlRegexMatcher,
    InputCrawlDataHTMLSourceStartURLControlsScrapeCrawlProductMatcher,
]


class InputCrawlDataHTMLSourceStartURLControls(TypedDict, total=False):
    """Limits and filters for page discovery."""

    exclude: Iterable[InputCrawlDataHTMLSourceStartURLControlsExclude]
    """Pages to skip entirely, even when they match `follow` or `scrape`."""

    follow: Iterable[InputCrawlDataHTMLSourceStartURLControlsFollow]
    """Links to follow from each page. Follows all links when omitted."""

    follow_subdomains: Annotated[bool, PropertyInfo(alias="followSubdomains")]
    """Follow links to subdomains."""

    languages: Union[
        Literal["same_as_start_url"],
        List[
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
        ],
    ]
    """
    Only follow pages in these languages, or `same_as_start_url` to match the start
    page. Follows all when omitted.
    """

    max_depth: Annotated[int, PropertyInfo(alias="maxDepth")]
    """Maximum link depth, where the start page is depth `0`. No limit when omitted."""

    max_urls: Annotated[int, PropertyInfo(alias="maxUrls")]
    """Maximum number of pages to fetch, up to 100,000.

    Credits are reserved for this many pages, and unused ones are refunded.
    """

    scrape: Iterable[InputCrawlDataHTMLSourceStartURLControlsScrape]
    """Pages to return in the results. Returns every page when omitted."""


class InputCrawlDataHTMLSourceStartURL(TypedDict, total=False):
    """Discover pages by following links from one URL."""

    type: Required[Literal["start_url"]]
    """Follow links from one URL."""

    url: Required[str]
    """Page where crawling begins. A URL without a scheme is treated as `https://`."""

    controls: InputCrawlDataHTMLSourceStartURLControls
    """Limits and filters for page discovery."""


class InputCrawlDataHTMLSourceSitemapControlsExcludeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataHTMLSourceSitemapControlsExcludeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataHTMLSourceSitemapControlsExclude: TypeAlias = Union[
    InputCrawlDataHTMLSourceSitemapControlsExcludeCrawlRegexMatcher,
    InputCrawlDataHTMLSourceSitemapControlsExcludeCrawlProductMatcher,
]


class InputCrawlDataHTMLSourceSitemapControlsScrapeCrawlRegexMatcher(TypedDict, total=False):
    """Pages whose URL matches a regex pattern."""

    kind: Required[Literal["regex"]]
    """Match pages by URL pattern."""

    pattern: Required[str]
    """Regular expression matched against the page URL."""


class InputCrawlDataHTMLSourceSitemapControlsScrapeCrawlProductMatcher(TypedDict, total=False):
    """Product detail pages."""

    kind: Required[Literal["product"]]
    """Match product detail pages."""


InputCrawlDataHTMLSourceSitemapControlsScrape: TypeAlias = Union[
    InputCrawlDataHTMLSourceSitemapControlsScrapeCrawlRegexMatcher,
    InputCrawlDataHTMLSourceSitemapControlsScrapeCrawlProductMatcher,
]


class InputCrawlDataHTMLSourceSitemapControls(TypedDict, total=False):
    """Limits and filters for the sitemap URLs."""

    exclude: Iterable[InputCrawlDataHTMLSourceSitemapControlsExclude]
    """Sitemap pages to skip, even when they match `scrape`."""

    exclude_paths: Annotated[SequenceNotStr[str], PropertyInfo(alias="excludePaths")]
    """
    Skip sitemap URLs that contain these path fragments, on top of `scrape` and
    `exclude`. `[]` keeps every URL.
    """

    max_urls: Annotated[int, PropertyInfo(alias="maxUrls")]
    """Maximum number of pages to fetch, up to 100,000.

    Credits are reserved for this many pages, and unused ones are refunded.
    """

    scrape: Iterable[InputCrawlDataHTMLSourceSitemapControlsScrape]
    """Sitemap pages to return in the results. Returns every listed page when omitted."""


class InputCrawlDataHTMLSourceSitemap(TypedDict, total=False):
    """Scrape every page in a domain's sitemap. Links on those pages are not followed."""

    domain: Required[str]
    """Domain whose sitemap lists the pages to scrape.

    A full URL is reduced to its domain.
    """

    type: Required[Literal["sitemap"]]
    """Scrape the URLs in the domain's sitemap."""

    controls: InputCrawlDataHTMLSourceSitemapControls
    """Limits and filters for the sitemap URLs."""


InputCrawlDataHTMLSource: TypeAlias = Union[InputCrawlDataHTMLSourceStartURL, InputCrawlDataHTMLSourceSitemap]


class InputCrawlDataHTMLOptionsPdf(TypedDict, total=False):
    """Whether to parse PDFs and which pages to read."""

    end: int
    """Last page to parse. Defaults to the end of the document."""

    ocr: bool
    """Read scanned PDF pages with OCR. Pages that already have text are kept as is."""

    should_parse: Annotated[bool, PropertyInfo(alias="shouldParse")]
    """Parse PDF URLs. When false, PDFs fail with `PDF_SKIPPED`."""

    start: int
    """First page to parse, starting at 1."""


class InputCrawlDataHTMLOptions(TypedDict, total=False):
    """Options for HTML output."""

    country: Literal[
        "ad",
        "ae",
        "af",
        "ag",
        "ai",
        "al",
        "am",
        "ao",
        "ar",
        "at",
        "au",
        "aw",
        "az",
        "ba",
        "bb",
        "bd",
        "be",
        "bf",
        "bg",
        "bh",
        "bi",
        "bj",
        "bm",
        "bn",
        "bo",
        "bq",
        "br",
        "bs",
        "bw",
        "by",
        "bz",
        "ca",
        "cd",
        "cf",
        "cg",
        "ch",
        "ci",
        "cl",
        "cm",
        "cn",
        "co",
        "cr",
        "cv",
        "cw",
        "cy",
        "cz",
        "de",
        "dj",
        "dk",
        "dm",
        "do",
        "dz",
        "ec",
        "ee",
        "eg",
        "es",
        "et",
        "fi",
        "fj",
        "fr",
        "ga",
        "gb",
        "gd",
        "ge",
        "gf",
        "gg",
        "gh",
        "gm",
        "gn",
        "gp",
        "gq",
        "gr",
        "gt",
        "gu",
        "gw",
        "gy",
        "hk",
        "hn",
        "hr",
        "ht",
        "hu",
        "id",
        "ie",
        "il",
        "im",
        "in",
        "iq",
        "ir",
        "is",
        "it",
        "je",
        "jm",
        "jo",
        "jp",
        "ke",
        "kg",
        "kh",
        "kn",
        "kr",
        "kw",
        "ky",
        "kz",
        "la",
        "lb",
        "lc",
        "lk",
        "lr",
        "ls",
        "lt",
        "lu",
        "lv",
        "ly",
        "ma",
        "mc",
        "md",
        "me",
        "mf",
        "mg",
        "mk",
        "ml",
        "mm",
        "mn",
        "mo",
        "mq",
        "mr",
        "mt",
        "mu",
        "mv",
        "mw",
        "mx",
        "my",
        "mz",
        "na",
        "nc",
        "ne",
        "ng",
        "ni",
        "nl",
        "no",
        "np",
        "nz",
        "om",
        "pa",
        "pe",
        "pf",
        "pg",
        "ph",
        "pk",
        "pl",
        "pr",
        "ps",
        "pt",
        "py",
        "qa",
        "re",
        "ro",
        "rs",
        "ru",
        "rw",
        "sa",
        "sc",
        "sd",
        "se",
        "sg",
        "si",
        "sk",
        "sl",
        "sm",
        "sn",
        "so",
        "sr",
        "ss",
        "st",
        "sv",
        "sx",
        "sy",
        "sz",
        "tc",
        "td",
        "tg",
        "th",
        "tj",
        "tl",
        "tm",
        "tn",
        "tr",
        "tt",
        "tw",
        "tz",
        "ua",
        "ug",
        "us",
        "uy",
        "uz",
        "vc",
        "ve",
        "vg",
        "vi",
        "vn",
        "ye",
        "yt",
        "za",
        "zm",
        "zw",
    ]
    """Country to fetch from, as an ISO 3166-1 alpha-2 code."""

    exclude_selectors: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="excludeSelectors")]
    """Remove elements matching these CSS selectors.

    Applied after `includeSelectors`, so an element matching both is removed.
    """

    include_selectors: Annotated[Optional[SequenceNotStr[str]], PropertyInfo(alias="includeSelectors")]
    """Keep only elements matching these CSS selectors.

    Filtered pages ignore `maxAgeMs`.
    """

    max_age_ms: Annotated[Optional[int], PropertyInfo(alias="maxAgeMs")]
    """Maximum cache age in milliseconds.

    Defaults to 3 days (259200000 ms). Maximum: 1 year (31536000000 ms). `0` fetches
    fresh.
    """

    pdf: InputCrawlDataHTMLOptionsPdf
    """Whether to parse PDFs and which pages to read."""

    settle_animations: Annotated[bool, PropertyInfo(alias="settleAnimations")]
    """Wait for CSS animations to finish before extracting, on browser-rendered pages."""

    use_main_content_only: Annotated[bool, PropertyInfo(alias="useMainContentOnly")]
    """Return the main content without navigation or footers."""

    wait_for_ms: Annotated[int, PropertyInfo(alias="waitForMs")]
    """How long to wait after initial page load, in milliseconds. `0` waits 500 ms."""


class InputCrawlDataHTML(TypedDict, total=False):
    """Crawl pages and return HTML."""

    format: Required[Literal["html"]]
    """Return page content as HTML."""

    source: Required[InputCrawlDataHTMLSource]
    """How to find pages to crawl."""

    options: InputCrawlDataHTMLOptions
    """Options for HTML output."""


InputCrawlData: TypeAlias = Union[InputCrawlDataBatchUnifiedCrawlData, InputCrawlDataMarkdown, InputCrawlDataHTML]


class InputCrawl(TypedDict, total=False):
    """Crawl pages starting from a URL or from a domain's sitemap."""

    data: Required[InputCrawlData]
    """Where to find pages, with the formats and options to apply to each page."""

    mode: Required[Literal["crawl"]]
    """Discover and scrape pages from `data.source`."""


Input: TypeAlias = Union[InputScrape, InputCrawl]


class Webhook(TypedDict, total=False):
    """Webhook to notify when the batch finishes.

    Pass `retry: {}` for automatic retries, or omit `retry` for a single attempt.
    """

    url: Required[str]
    """
    Public HTTP or HTTPS URL that receives the `batch.completed`, `batch.failed`, or
    `batch.cancelled` event.
    """

    retry: RetryConfigParam
    """Automatic retry settings. Pass `{}` for the default schedule."""
