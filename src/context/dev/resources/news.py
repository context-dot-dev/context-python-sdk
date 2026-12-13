# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..types import news_search_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.news_search_response import NewsSearchResponse

__all__ = ["NewsResource", "AsyncNewsResource"]


class NewsResource(SyncAPIResource):
    """Search live and historical news by company or with a natural-language query."""

    @cached_property
    def with_raw_response(self) -> NewsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return NewsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> NewsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return NewsResourceWithStreamingResponse(self)

    def search(
        self,
        *,
        search_by: news_search_params.SearchBy,
        cursor: Optional[str] | Omit = omit,
        filter_by: news_search_params.FilterBy | Omit = omit,
        limit: int | Omit = omit,
        policies: SequenceNotStr[str] | Omit = omit,
        sort_by: news_search_params.SortBy | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewsSearchResponse:
        """
        Find news about a company by name, domain, ticker, or ISIN, or search all news
        with a natural-language query. Each article includes its publisher, type of
        coverage, and, for company searches, whether the company is the main subject.
        Narrow results by publisher, country, language, article type, or publish date.

        Args:
          search_by: What to search for: news about a specific company, or a natural-language query
              across all news.

          cursor: Cursor from the previous page's `next_cursor`. Omit for the first page.

          filter_by: Filters for the results. Use at most one of `sourceDomain`, `sourceCountry`,
              `articleLanguage`, or `articleType`, optionally combined with `date` (epoch
              milliseconds).

          limit: Maximum number of articles to return per page.

          policies: Access policy IDs to apply; each URL must pass all of them. Requires access
              policies enabled for your organization; otherwise returns
              `ACCESS_POLICIES_NOT_ENABLED`.

          sort_by: How to order results. Company searches default to `newest`; natural-language
              searches always use `relevance`.

          tags: Labels for this request. Filter usage and request logs by them in the dashboard
              or with `GET /org/logs`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/news/search",
            body=maybe_transform(
                {
                    "search_by": search_by,
                    "cursor": cursor,
                    "filter_by": filter_by,
                    "limit": limit,
                    "policies": policies,
                    "sort_by": sort_by,
                    "tags": tags,
                },
                news_search_params.NewsSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NewsSearchResponse,
        )


class AsyncNewsResource(AsyncAPIResource):
    """Search live and historical news by company or with a natural-language query."""

    @cached_property
    def with_raw_response(self) -> AsyncNewsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncNewsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncNewsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return AsyncNewsResourceWithStreamingResponse(self)

    async def search(
        self,
        *,
        search_by: news_search_params.SearchBy,
        cursor: Optional[str] | Omit = omit,
        filter_by: news_search_params.FilterBy | Omit = omit,
        limit: int | Omit = omit,
        policies: SequenceNotStr[str] | Omit = omit,
        sort_by: news_search_params.SortBy | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewsSearchResponse:
        """
        Find news about a company by name, domain, ticker, or ISIN, or search all news
        with a natural-language query. Each article includes its publisher, type of
        coverage, and, for company searches, whether the company is the main subject.
        Narrow results by publisher, country, language, article type, or publish date.

        Args:
          search_by: What to search for: news about a specific company, or a natural-language query
              across all news.

          cursor: Cursor from the previous page's `next_cursor`. Omit for the first page.

          filter_by: Filters for the results. Use at most one of `sourceDomain`, `sourceCountry`,
              `articleLanguage`, or `articleType`, optionally combined with `date` (epoch
              milliseconds).

          limit: Maximum number of articles to return per page.

          policies: Access policy IDs to apply; each URL must pass all of them. Requires access
              policies enabled for your organization; otherwise returns
              `ACCESS_POLICIES_NOT_ENABLED`.

          sort_by: How to order results. Company searches default to `newest`; natural-language
              searches always use `relevance`.

          tags: Labels for this request. Filter usage and request logs by them in the dashboard
              or with `GET /org/logs`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/news/search",
            body=await async_maybe_transform(
                {
                    "search_by": search_by,
                    "cursor": cursor,
                    "filter_by": filter_by,
                    "limit": limit,
                    "policies": policies,
                    "sort_by": sort_by,
                    "tags": tags,
                },
                news_search_params.NewsSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NewsSearchResponse,
        )


class NewsResourceWithRawResponse:
    def __init__(self, news: NewsResource) -> None:
        self._news = news

        self.search = to_raw_response_wrapper(
            news.search,
        )


class AsyncNewsResourceWithRawResponse:
    def __init__(self, news: AsyncNewsResource) -> None:
        self._news = news

        self.search = async_to_raw_response_wrapper(
            news.search,
        )


class NewsResourceWithStreamingResponse:
    def __init__(self, news: NewsResource) -> None:
        self._news = news

        self.search = to_streamed_response_wrapper(
            news.search,
        )


class AsyncNewsResourceWithStreamingResponse:
    def __init__(self, news: AsyncNewsResource) -> None:
        self._news = news

        self.search = async_to_streamed_response_wrapper(
            news.search,
        )
