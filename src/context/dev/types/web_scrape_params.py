# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "WebScrapeParams",
    "ChangesParams",
    "Formats",
    "HighlightsParams",
    "ImageParams",
    "JsonParams",
    "MarkdownParams",
    "NetworkParams",
    "ParseParams",
    "ParseParamsCustomParser",
    "ParseParamsCustomParserRules",
    "ParseParamsCustomParserRulesUnionMember1",
    "ParseParamsPrebuiltParser",
    "ProductParams",
    "ScreenshotParams",
    "ScreenshotParamsArea",
    "ScreenshotParamsAreaElement",
    "ScreenshotParamsAreaRectangle",
    "SharedParams",
    "SharedParamsAction",
    "SharedParamsActionPerform",
    "SharedParamsActionScroll",
    "SharedParamsActionWait",
    "SharedParamsActionWaitFor",
    "SharedParamsCustomProxy",
    "SharedParamsParsers",
    "SharedParamsParsersPdf",
    "SharedParamsProfile",
    "SharedParamsProfileExisting",
    "SharedParamsProfileNew",
    "SharedParamsViewport",
    "Swarm",
    "TimeoutOpts",
]


class WebScrapeParams(TypedDict, total=False):
    url: Required[str]
    """Public HTTP or HTTPS URL to scrape."""

    allow_partial_formats: Annotated[bool, PropertyInfo(alias="allowPartialFormats")]
    """
    When keyless, return requested Markdown, HTML or custom parse results and report
    a per-output error for screenshots, images, bytes, JSON, highlights or product
    data. Requires at least one supported output. Other restrictions and
    authenticated requests are unchanged.
    """

    changes_params: Annotated[ChangesParams, PropertyInfo(alias="changesParams")]
    """Options for the `changes` output. Use with `formats.changes: true`."""

    formats: Formats
    """Outputs to return.

    Turn on as many as you need in one request. Defaults to Markdown
    (`{ "markdown": true }`).
    """

    highlights_params: Annotated[HighlightsParams, PropertyInfo(alias="highlightsParams")]
    """Query for the `highlights` output. Required with `formats.highlights: true`."""

    image_params: Annotated[ImageParams, PropertyInfo(alias="imageParams")]
    """Options for the `images` output. Use with `formats.images: true`."""

    json_params: Annotated[JsonParams, PropertyInfo(alias="jsonParams")]
    """Schema and instructions for the `json` output.

    Required with `formats.json: true`.
    """

    markdown_params: Annotated[MarkdownParams, PropertyInfo(alias="markdownParams")]
    """Options for the `markdown` output. Use with `formats.markdown: true`."""

    max_age_ms: Annotated[int, PropertyInfo(alias="maxAgeMs")]
    """Maximum age of a cached result, in milliseconds.

    `0` always fetches fresh. Defaults to 3 days.
    """

    network_params: Annotated[NetworkParams, PropertyInfo(alias="networkParams")]
    """URL patterns for the `network` output. Required with `formats.network: true`."""

    parse_params: Annotated[ParseParams, PropertyInfo(alias="parseParams")]
    """Your own CSS rules or a prebuilt parser, for the `parsed` output.

    Required with `formats.parse: true`.
    """

    policies: SequenceNotStr[str]
    """IDs of access policies to apply.

    A URL must pass all of them. Access policies must be enabled for your
    organization.
    """

    product_params: Annotated[ProductParams, PropertyInfo(alias="productParams")]
    """Options for the `product` output. Use with `formats.product: true`."""

    screenshot_params: Annotated[ScreenshotParams, PropertyInfo(alias="screenshotParams")]
    """Options for the `screenshot` output. Use with `formats.screenshot: true`."""

    shared_params: Annotated[SharedParams, PropertyInfo(alias="sharedParams")]
    """Browser and content settings for every output."""

    swarm: Swarm
    """
    Reuse equivalent successful public scrapes at no additional charge for up to 24
    hours, subject to maxAgeMs. Requires authentication. Unavailable with ZDR,
    credentials, custom proxies, actions, network capture or change detection.
    """

    tags: SequenceNotStr[str]
    """Labels for this request.

    Filter usage and logs by them in the dashboard or with `GET /org/logs`.
    """

    timeout_opts: Annotated[TimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """How long to wait, and what to return when time runs out."""

    zdr: Literal["enabled", "disabled"]
    """`enabled` turns on zero data retention.

    Returns 403 `ZDR_NOT_ENABLED` unless your organization has ZDR.
    """


class ChangesParams(TypedDict, total=False):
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


class Formats(TypedDict, total=False):
    """Outputs to return.

    Turn on as many as you need in one request. Defaults to Markdown (`{ "markdown": true }`).
    """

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


class HighlightsParams(TypedDict, total=False):
    """Query for the `highlights` output. Required with `formats.highlights: true`."""

    query: Required[str]
    """Question or topic to find relevant passages for."""

    max_characters: Annotated[int, PropertyInfo(alias="maxCharacters")]
    """Maximum combined length of the returned passages, in characters."""


class ImageParams(TypedDict, total=False):
    """Options for the `images` output. Use with `formats.images: true`."""

    dedupe: Literal["none", "visual"]
    """`visual` drops duplicate images and keeps the largest copy."""

    enrich: List[Literal["dimensions", "classification", "file"]]
    """
    Extra details for each image: `dimensions` adds `width` and `height`,
    `classification` says what it shows, and `file` adds a hosted `fileUrl`.
    """


class JsonParams(TypedDict, total=False):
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


class MarkdownParams(TypedDict, total=False):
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


class NetworkParams(TypedDict, total=False):
    """URL patterns for the `network` output. Required with `formats.network: true`."""

    urls: Required[SequenceNotStr[str]]
    """Full-URL patterns where `*` matches any characters."""


class ParseParamsCustomParserRulesUnionMember1(TypedDict, total=False):
    selector: Required[str]
    """CSS selector to match within the current page or parent rule."""

    output: Union[Literal["text", "html"], str, object]
    """
    What to return: `text`, `html`, an attribute such as `@href`, or nested field
    rules. Defaults to `text`.
    """

    type: Literal["item", "list"]
    """Return the first match with `item` or all matches with `list`."""


ParseParamsCustomParserRules: TypeAlias = Union[str, ParseParamsCustomParserRulesUnionMember1]


class ParseParamsCustomParser(TypedDict, total=False):
    rules: Required[Dict[str, ParseParamsCustomParserRules]]
    """
    Output field names mapped to a CSS selector, such as `h1` or `a@href`, or a rule
    object. Up to 100 fields, nested up to 5 levels.
    """

    type: Literal["custom"]
    """Extract fields with custom CSS rules. The default when `type` is omitted."""


class ParseParamsPrebuiltParser(TypedDict, total=False):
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


ParseParams: TypeAlias = Union[ParseParamsCustomParser, ParseParamsPrebuiltParser]


class ProductParams(TypedDict, total=False):
    """Options for the `product` output. Use with `formats.product: true`."""

    dedupe_images: Annotated[bool, PropertyInfo(alias="dedupeImages")]
    """Drop duplicate product images and keep the largest copy."""

    use_ai_fallback: Annotated[bool, PropertyInfo(alias="useAIFallback")]
    """Ignored. The AI fallback runs automatically."""


class ScreenshotParamsAreaElement(TypedDict, total=False):
    selector: Required[str]
    """CSS selector matching exactly one visible element."""


class ScreenshotParamsAreaRectangle(TypedDict, total=False):
    """Rectangle to capture, in pixels from the document origin."""

    height: Required[int]
    """Height of the capture in pixels."""

    width: Required[int]
    """Width of the capture in pixels."""

    x: Required[int]
    """Left edge of the capture, in pixels from the document origin."""

    y: Required[int]
    """Top edge of the capture, in pixels from the document origin."""


ScreenshotParamsArea: TypeAlias = Union[
    Literal["viewport", "fullPage"], ScreenshotParamsAreaElement, ScreenshotParamsAreaRectangle
]


class ScreenshotParams(TypedDict, total=False):
    """Options for the `screenshot` output. Use with `formats.screenshot: true`."""

    area: ScreenshotParamsArea
    """What to capture: `viewport`, `fullPage`, one element, or a rectangle.

    Up to 40 megapixels.
    """

    format: Literal["png", "jpeg", "webp"]
    """Image format for the screenshot."""


class SharedParamsActionPerform(TypedDict, total=False):
    action: Required[str]
    """One browser instruction, such as clicking a button or entering text."""

    type: Required[Literal["perform"]]
    """Follow a plain-language instruction."""


class SharedParamsActionScroll(TypedDict, total=False):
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


class SharedParamsActionWait(TypedDict, total=False):
    milliseconds: Required[int]
    """How long to pause before the next action, in milliseconds."""

    type: Required[Literal["wait"]]
    """Pause for a fixed time."""


class SharedParamsActionWaitFor(TypedDict, total=False):
    selector: Required[str]
    """CSS selector to wait for before continuing."""

    type: Required[Literal["waitFor"]]
    """Wait for an element matching `selector`."""


SharedParamsAction: TypeAlias = Union[
    SharedParamsActionPerform, SharedParamsActionScroll, SharedParamsActionWait, SharedParamsActionWaitFor
]


class SharedParamsCustomProxy(TypedDict, total=False):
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


class SharedParamsParsersPdf(TypedDict, total=False):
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


class SharedParamsParsers(TypedDict, total=False):
    """Options for parsing documents such as PDFs."""

    pdf: SharedParamsParsersPdf
    """Page range, OCR, and page markers for PDFs."""


class SharedParamsProfileExisting(TypedDict, total=False):
    profile_id: Required[Annotated[str, PropertyInfo(alias="profileId")]]
    """ID of the browser profile, from `profile.id` in an earlier scrape response."""

    type: Required[Literal["existing"]]
    """Reuse a saved browser profile."""


class SharedParamsProfileNew(TypedDict, total=False):
    identifier: Required[str]
    """Username or email address for the website."""

    password: Required[str]
    """Password for the website. Used to sign in and never stored."""

    type: Required[Literal["new"]]
    """Sign in and save a new browser profile."""

    description: str
    """Label for the profile, shown by `GET /org/browser/profiles`."""


SharedParamsProfile: TypeAlias = Union[SharedParamsProfileExisting, SharedParamsProfileNew]


class SharedParamsViewport(TypedDict, total=False):
    """Browser window size in pixels.

    Defaults to 1920 × 1080. If you set only one side, `width` defaults to 1440 and `height` to 900.
    """

    height: int
    """Browser viewport height in pixels."""

    width: int
    """Browser viewport width in pixels."""


class SharedParams(TypedDict, total=False):
    """Browser and content settings for every output."""

    actions: Iterable[SharedParamsAction]
    """Browser steps to run, in order, before capture.

    Requires pay as you go or a subscription. Skips the cache. On synchronous
    scrapes, returning requested HTML, a screenshot, or both after a failed or
    skipped step incurs a single 2-credit base charge. Normal burst pricing and
    exemptions apply.
    """

    country: str
    """Country to scrape from, as an ISO 3166-1 alpha-2 code such as `US`."""

    custom_proxy: Annotated[SharedParamsCustomProxy, PropertyInfo(alias="customProxy")]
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

    parsers: SharedParamsParsers
    """Options for parsing documents such as PDFs."""

    profile: SharedParamsProfile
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

    viewport: SharedParamsViewport
    """Browser window size in pixels.

    Defaults to 1920 × 1080. If you set only one side, `width` defaults to 1440 and
    `height` to 900.
    """

    wait_for: Annotated[Union[int, str], PropertyInfo(alias="waitFor")]
    """Time to wait before capture, in milliseconds, or a CSS selector to wait for.

    Defaults to 500 ms, or 2000 ms when `includeFrames` is `true` or the URL ends in
    `.xml`.
    """


class Swarm(TypedDict, total=False):
    """
    Reuse equivalent successful public scrapes at no additional charge for up to 24 hours, subject to maxAgeMs. Requires authentication. Unavailable with ZDR, credentials, custom proxies, actions, network capture or change detection.
    """

    id: Required[str]
    """Share this ID across agents in the same organization.

    Use a new ID for each research run.
    """

    once: bool
    """For a repeat, return only the swarm acknowledgment instead of the page."""


class TimeoutOpts(TypedDict, total=False):
    """How long to wait, and what to return when time runs out."""

    milliseconds: Required[int]
    """Time limit in milliseconds."""

    behavior: Literal["fail", "return-partial"]
    """`fail` returns 408 at the deadline.

    `return-partial` returns whatever finished in time. `return-partial` requires at
    least 5000 ms. On `POST /web/scrape`, a single late output fails with
    `REQUEST_TIMEOUT` inside a 200 response either way.
    """
