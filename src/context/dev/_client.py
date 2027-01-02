# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import TYPE_CHECKING, Any, Mapping
from typing_extensions import Self, Literal, override

import httpx

from . import _exceptions
from ._qs import Querystring
from .types import client_search_params
from ._types import (
    Body,
    Omit,
    Query,
    Headers,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
    SequenceNotStr,
    omit,
    not_given,
)
from ._utils import (
    is_given,
    is_mapping_t,
    maybe_transform,
    get_async_library,
    async_maybe_transform,
)
from ._compat import cached_property
from ._version import __version__
from ._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._exceptions import APIStatusError
from ._base_client import (
    DEFAULT_MAX_RETRIES,
    SyncAPIClient,
    AsyncAPIClient,
    make_request_options,
)
from .types.search_response import SearchResponse

if TYPE_CHECKING:
    from .resources import (
        web,
        logs,
        news,
        agent,
        batch,
        brand,
        parse,
        people,
        browser,
        scholar,
        utility,
        feedback,
        industry,
        monitors,
        webhooks,
    )
    from .resources.web import WebResource, AsyncWebResource
    from .resources.logs import LogsResource, AsyncLogsResource
    from .resources.news import NewsResource, AsyncNewsResource
    from .resources.agent import AgentResource, AsyncAgentResource
    from .resources.batch import BatchResource, AsyncBatchResource
    from .resources.brand import BrandResource, AsyncBrandResource
    from .resources.parse import ParseResource, AsyncParseResource
    from .resources.people import PeopleResource, AsyncPeopleResource
    from .resources.scholar import ScholarResource, AsyncScholarResource
    from .resources.utility import UtilityResource, AsyncUtilityResource
    from .resources.feedback import FeedbackResource, AsyncFeedbackResource
    from .resources.industry import IndustryResource, AsyncIndustryResource
    from .resources.monitors import MonitorsResource, AsyncMonitorsResource
    from .resources.browser.browser import BrowserResource, AsyncBrowserResource
    from .resources.webhooks.webhooks import WebhooksResource, AsyncWebhooksResource

__all__ = [
    "Timeout",
    "Transport",
    "ProxiesTypes",
    "RequestOptions",
    "ContextDev",
    "AsyncContextDev",
    "Client",
    "AsyncClient",
]


class ContextDev(SyncAPIClient):
    # client options
    api_key: str | None

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#client) for more details.
        http_client: httpx.Client | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new synchronous ContextDev client instance.

        This automatically infers the `api_key` argument from the `CONTEXT_DEV_API_KEY` environment variable if it is not provided.
        """
        if api_key is None:
            api_key = os.environ.get("CONTEXT_DEV_API_KEY")
        self.api_key = api_key

        if base_url is None:
            base_url = os.environ.get("CONTEXT_DEV_BASE_URL")
        if base_url is None:
            base_url = f"https://api.context.dev/v1"

        custom_headers_env = os.environ.get("CONTEXT_DEV_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def agent(self) -> AgentResource:
        """Give an agent a task and collect an answer or a list as it researches the web."""
        from .resources.agent import AgentResource

        return AgentResource(self)

    @cached_property
    def parse(self) -> ParseResource:
        """
        Turn PDFs, Word, Excel, PowerPoint, and 40+ other file types into clean Markdown.
        """
        from .resources.parse import ParseResource

        return ParseResource(self)

    @cached_property
    def web(self) -> WebResource:
        from .resources.web import WebResource

        return WebResource(self)

    @cached_property
    def brand(self) -> BrandResource:
        """
        Get a company's logos, colors, fonts, website styles, and social links from a single identifier.
        """
        from .resources.brand import BrandResource

        return BrandResource(self)

    @cached_property
    def industry(self) -> IndustryResource:
        """Turn websites into structured data, competitor lists, and font files."""
        from .resources.industry import IndustryResource

        return IndustryResource(self)

    @cached_property
    def utility(self) -> UtilityResource:
        """Warm up brand data before you need it, so lookups return faster."""
        from .resources.utility import UtilityResource

        return UtilityResource(self)

    @cached_property
    def monitors(self) -> MonitorsResource:
        """
        Watch pages, sitemaps, searches, and site data, and get alerted when something changes.
        """
        from .resources.monitors import MonitorsResource

        return MonitorsResource(self)

    @cached_property
    def batch(self) -> BatchResource:
        """Scrape up to 100,000 URLs or crawl a whole site in one request."""
        from .resources.batch import BatchResource

        return BatchResource(self)

    @cached_property
    def webhooks(self) -> WebhooksResource:
        from .resources.webhooks import WebhooksResource

        return WebhooksResource(self)

    @cached_property
    def people(self) -> PeopleResource:
        """
        Search 1 billion people, or turn a work email or profile URL into a full professional profile.
        """
        from .resources.people import PeopleResource

        return PeopleResource(self)

    @cached_property
    def news(self) -> NewsResource:
        """Search live and historical news from publishers worldwide."""
        from .resources.news import NewsResource

        return NewsResource(self)

    @cached_property
    def scholar(self) -> ScholarResource:
        """
        Search research papers from arXiv, Europe PMC, bioRxiv, medRxiv, ChemRxiv and PubMed.
        """
        from .resources.scholar import ScholarResource

        return ScholarResource(self)

    @cached_property
    def logs(self) -> LogsResource:
        """See what your organization sent, what came back, and what it cost."""
        from .resources.logs import LogsResource

        return LogsResource(self)

    @cached_property
    def browser(self) -> BrowserResource:
        from .resources.browser import BrowserResource

        return BrowserResource(self)

    @cached_property
    def feedback(self) -> FeedbackResource:
        """
        Report bugs, wrong results, and docs mismatches straight to the Context.dev team.
        """
        from .resources.feedback import FeedbackResource

        return FeedbackResource(self)

    @cached_property
    def with_raw_response(self) -> ContextDevWithRawResponse:
        return ContextDevWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ContextDevWithStreamedResponse:
        return ContextDevWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        api_key = self.api_key
        if api_key is None:
            return {}
        return {"Authorization": f"Bearer {api_key}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": "false",
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            api_key=api_key or self.api_key,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    def search(
        self,
        *,
        query: str,
        cursor: str | Omit = omit,
        index: client_search_params.Index | Omit = omit,
        limit: int | Omit = omit,
        policies: SequenceNotStr[str] | Omit = omit,
        swarm: client_search_params.Swarm | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        timeout_opts: client_search_params.TimeoutOpts | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SearchResponse:
        """
        Search the entire internet for web pages, news articles, research papers, 1
        billion people, and 100 million companies.

        Basic web searches, up to 10 results without highlights, work without an API
        key, with rate limits.

        Args:
          query: What to search for, in plain language. Up to 500 characters, or 5000 in `ultra`
              mode.

          cursor: `next_cursor` from the previous page. Keep the same `query`, `index`, and
              `limit`. Not available on `web`, which returns every result in one page.

          index: What to search: `web`, `news`, `scholar`, `people`, or `companies`, each with
              its own filters. Defaults to `web`.

          limit: Results per page.

          policies: IDs of access policies to apply. A URL must pass all of them. Access policies
              must be enabled for your organization.

          swarm: Return only results not yet claimed by this swarm in the last 24 hours. Requires
              authentication and is unavailable with zero data retention.

          tags: Labels for this request. Filter usage and logs by them in the dashboard or with
              `GET /org/logs`.

          timeout_opts: Time limit for the request. It fails with 408 when time runs out.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self.post(
            "/search",
            body=maybe_transform(
                {
                    "query": query,
                    "cursor": cursor,
                    "index": index,
                    "limit": limit,
                    "policies": policies,
                    "swarm": swarm,
                    "tags": tags,
                    "timeout_opts": timeout_opts,
                    "zdr": zdr,
                },
                client_search_params.ClientSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SearchResponse,
        )

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class AsyncContextDev(AsyncAPIClient):
    # client options
    api_key: str | None

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultAsyncHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#asyncclient) for more details.
        http_client: httpx.AsyncClient | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new async AsyncContextDev client instance.

        This automatically infers the `api_key` argument from the `CONTEXT_DEV_API_KEY` environment variable if it is not provided.
        """
        if api_key is None:
            api_key = os.environ.get("CONTEXT_DEV_API_KEY")
        self.api_key = api_key

        if base_url is None:
            base_url = os.environ.get("CONTEXT_DEV_BASE_URL")
        if base_url is None:
            base_url = f"https://api.context.dev/v1"

        custom_headers_env = os.environ.get("CONTEXT_DEV_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def agent(self) -> AsyncAgentResource:
        """Give an agent a task and collect an answer or a list as it researches the web."""
        from .resources.agent import AsyncAgentResource

        return AsyncAgentResource(self)

    @cached_property
    def parse(self) -> AsyncParseResource:
        """
        Turn PDFs, Word, Excel, PowerPoint, and 40+ other file types into clean Markdown.
        """
        from .resources.parse import AsyncParseResource

        return AsyncParseResource(self)

    @cached_property
    def web(self) -> AsyncWebResource:
        from .resources.web import AsyncWebResource

        return AsyncWebResource(self)

    @cached_property
    def brand(self) -> AsyncBrandResource:
        """
        Get a company's logos, colors, fonts, website styles, and social links from a single identifier.
        """
        from .resources.brand import AsyncBrandResource

        return AsyncBrandResource(self)

    @cached_property
    def industry(self) -> AsyncIndustryResource:
        """Turn websites into structured data, competitor lists, and font files."""
        from .resources.industry import AsyncIndustryResource

        return AsyncIndustryResource(self)

    @cached_property
    def utility(self) -> AsyncUtilityResource:
        """Warm up brand data before you need it, so lookups return faster."""
        from .resources.utility import AsyncUtilityResource

        return AsyncUtilityResource(self)

    @cached_property
    def monitors(self) -> AsyncMonitorsResource:
        """
        Watch pages, sitemaps, searches, and site data, and get alerted when something changes.
        """
        from .resources.monitors import AsyncMonitorsResource

        return AsyncMonitorsResource(self)

    @cached_property
    def batch(self) -> AsyncBatchResource:
        """Scrape up to 100,000 URLs or crawl a whole site in one request."""
        from .resources.batch import AsyncBatchResource

        return AsyncBatchResource(self)

    @cached_property
    def webhooks(self) -> AsyncWebhooksResource:
        from .resources.webhooks import AsyncWebhooksResource

        return AsyncWebhooksResource(self)

    @cached_property
    def people(self) -> AsyncPeopleResource:
        """
        Search 1 billion people, or turn a work email or profile URL into a full professional profile.
        """
        from .resources.people import AsyncPeopleResource

        return AsyncPeopleResource(self)

    @cached_property
    def news(self) -> AsyncNewsResource:
        """Search live and historical news from publishers worldwide."""
        from .resources.news import AsyncNewsResource

        return AsyncNewsResource(self)

    @cached_property
    def scholar(self) -> AsyncScholarResource:
        """
        Search research papers from arXiv, Europe PMC, bioRxiv, medRxiv, ChemRxiv and PubMed.
        """
        from .resources.scholar import AsyncScholarResource

        return AsyncScholarResource(self)

    @cached_property
    def logs(self) -> AsyncLogsResource:
        """See what your organization sent, what came back, and what it cost."""
        from .resources.logs import AsyncLogsResource

        return AsyncLogsResource(self)

    @cached_property
    def browser(self) -> AsyncBrowserResource:
        from .resources.browser import AsyncBrowserResource

        return AsyncBrowserResource(self)

    @cached_property
    def feedback(self) -> AsyncFeedbackResource:
        """
        Report bugs, wrong results, and docs mismatches straight to the Context.dev team.
        """
        from .resources.feedback import AsyncFeedbackResource

        return AsyncFeedbackResource(self)

    @cached_property
    def with_raw_response(self) -> AsyncContextDevWithRawResponse:
        return AsyncContextDevWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncContextDevWithStreamedResponse:
        return AsyncContextDevWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        api_key = self.api_key
        if api_key is None:
            return {}
        return {"Authorization": f"Bearer {api_key}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": f"async:{get_async_library()}",
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            api_key=api_key or self.api_key,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    async def search(
        self,
        *,
        query: str,
        cursor: str | Omit = omit,
        index: client_search_params.Index | Omit = omit,
        limit: int | Omit = omit,
        policies: SequenceNotStr[str] | Omit = omit,
        swarm: client_search_params.Swarm | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        timeout_opts: client_search_params.TimeoutOpts | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SearchResponse:
        """
        Search the entire internet for web pages, news articles, research papers, 1
        billion people, and 100 million companies.

        Basic web searches, up to 10 results without highlights, work without an API
        key, with rate limits.

        Args:
          query: What to search for, in plain language. Up to 500 characters, or 5000 in `ultra`
              mode.

          cursor: `next_cursor` from the previous page. Keep the same `query`, `index`, and
              `limit`. Not available on `web`, which returns every result in one page.

          index: What to search: `web`, `news`, `scholar`, `people`, or `companies`, each with
              its own filters. Defaults to `web`.

          limit: Results per page.

          policies: IDs of access policies to apply. A URL must pass all of them. Access policies
              must be enabled for your organization.

          swarm: Return only results not yet claimed by this swarm in the last 24 hours. Requires
              authentication and is unavailable with zero data retention.

          tags: Labels for this request. Filter usage and logs by them in the dashboard or with
              `GET /org/logs`.

          timeout_opts: Time limit for the request. It fails with 408 when time runs out.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self.post(
            "/search",
            body=await async_maybe_transform(
                {
                    "query": query,
                    "cursor": cursor,
                    "index": index,
                    "limit": limit,
                    "policies": policies,
                    "swarm": swarm,
                    "tags": tags,
                    "timeout_opts": timeout_opts,
                    "zdr": zdr,
                },
                client_search_params.ClientSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SearchResponse,
        )

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class ContextDevWithRawResponse:
    _client: ContextDev

    def __init__(self, client: ContextDev) -> None:
        self._client = client

        self.search = to_raw_response_wrapper(
            client.search,
        )

    @cached_property
    def agent(self) -> agent.AgentResourceWithRawResponse:
        """Give an agent a task and collect an answer or a list as it researches the web."""
        from .resources.agent import AgentResourceWithRawResponse

        return AgentResourceWithRawResponse(self._client.agent)

    @cached_property
    def parse(self) -> parse.ParseResourceWithRawResponse:
        """
        Turn PDFs, Word, Excel, PowerPoint, and 40+ other file types into clean Markdown.
        """
        from .resources.parse import ParseResourceWithRawResponse

        return ParseResourceWithRawResponse(self._client.parse)

    @cached_property
    def web(self) -> web.WebResourceWithRawResponse:
        from .resources.web import WebResourceWithRawResponse

        return WebResourceWithRawResponse(self._client.web)

    @cached_property
    def brand(self) -> brand.BrandResourceWithRawResponse:
        """
        Get a company's logos, colors, fonts, website styles, and social links from a single identifier.
        """
        from .resources.brand import BrandResourceWithRawResponse

        return BrandResourceWithRawResponse(self._client.brand)

    @cached_property
    def industry(self) -> industry.IndustryResourceWithRawResponse:
        """Turn websites into structured data, competitor lists, and font files."""
        from .resources.industry import IndustryResourceWithRawResponse

        return IndustryResourceWithRawResponse(self._client.industry)

    @cached_property
    def utility(self) -> utility.UtilityResourceWithRawResponse:
        """Warm up brand data before you need it, so lookups return faster."""
        from .resources.utility import UtilityResourceWithRawResponse

        return UtilityResourceWithRawResponse(self._client.utility)

    @cached_property
    def monitors(self) -> monitors.MonitorsResourceWithRawResponse:
        """
        Watch pages, sitemaps, searches, and site data, and get alerted when something changes.
        """
        from .resources.monitors import MonitorsResourceWithRawResponse

        return MonitorsResourceWithRawResponse(self._client.monitors)

    @cached_property
    def batch(self) -> batch.BatchResourceWithRawResponse:
        """Scrape up to 100,000 URLs or crawl a whole site in one request."""
        from .resources.batch import BatchResourceWithRawResponse

        return BatchResourceWithRawResponse(self._client.batch)

    @cached_property
    def webhooks(self) -> webhooks.WebhooksResourceWithRawResponse:
        from .resources.webhooks import WebhooksResourceWithRawResponse

        return WebhooksResourceWithRawResponse(self._client.webhooks)

    @cached_property
    def people(self) -> people.PeopleResourceWithRawResponse:
        """
        Search 1 billion people, or turn a work email or profile URL into a full professional profile.
        """
        from .resources.people import PeopleResourceWithRawResponse

        return PeopleResourceWithRawResponse(self._client.people)

    @cached_property
    def news(self) -> news.NewsResourceWithRawResponse:
        """Search live and historical news from publishers worldwide."""
        from .resources.news import NewsResourceWithRawResponse

        return NewsResourceWithRawResponse(self._client.news)

    @cached_property
    def scholar(self) -> scholar.ScholarResourceWithRawResponse:
        """
        Search research papers from arXiv, Europe PMC, bioRxiv, medRxiv, ChemRxiv and PubMed.
        """
        from .resources.scholar import ScholarResourceWithRawResponse

        return ScholarResourceWithRawResponse(self._client.scholar)

    @cached_property
    def logs(self) -> logs.LogsResourceWithRawResponse:
        """See what your organization sent, what came back, and what it cost."""
        from .resources.logs import LogsResourceWithRawResponse

        return LogsResourceWithRawResponse(self._client.logs)

    @cached_property
    def browser(self) -> browser.BrowserResourceWithRawResponse:
        from .resources.browser import BrowserResourceWithRawResponse

        return BrowserResourceWithRawResponse(self._client.browser)

    @cached_property
    def feedback(self) -> feedback.FeedbackResourceWithRawResponse:
        """
        Report bugs, wrong results, and docs mismatches straight to the Context.dev team.
        """
        from .resources.feedback import FeedbackResourceWithRawResponse

        return FeedbackResourceWithRawResponse(self._client.feedback)


class AsyncContextDevWithRawResponse:
    _client: AsyncContextDev

    def __init__(self, client: AsyncContextDev) -> None:
        self._client = client

        self.search = async_to_raw_response_wrapper(
            client.search,
        )

    @cached_property
    def agent(self) -> agent.AsyncAgentResourceWithRawResponse:
        """Give an agent a task and collect an answer or a list as it researches the web."""
        from .resources.agent import AsyncAgentResourceWithRawResponse

        return AsyncAgentResourceWithRawResponse(self._client.agent)

    @cached_property
    def parse(self) -> parse.AsyncParseResourceWithRawResponse:
        """
        Turn PDFs, Word, Excel, PowerPoint, and 40+ other file types into clean Markdown.
        """
        from .resources.parse import AsyncParseResourceWithRawResponse

        return AsyncParseResourceWithRawResponse(self._client.parse)

    @cached_property
    def web(self) -> web.AsyncWebResourceWithRawResponse:
        from .resources.web import AsyncWebResourceWithRawResponse

        return AsyncWebResourceWithRawResponse(self._client.web)

    @cached_property
    def brand(self) -> brand.AsyncBrandResourceWithRawResponse:
        """
        Get a company's logos, colors, fonts, website styles, and social links from a single identifier.
        """
        from .resources.brand import AsyncBrandResourceWithRawResponse

        return AsyncBrandResourceWithRawResponse(self._client.brand)

    @cached_property
    def industry(self) -> industry.AsyncIndustryResourceWithRawResponse:
        """Turn websites into structured data, competitor lists, and font files."""
        from .resources.industry import AsyncIndustryResourceWithRawResponse

        return AsyncIndustryResourceWithRawResponse(self._client.industry)

    @cached_property
    def utility(self) -> utility.AsyncUtilityResourceWithRawResponse:
        """Warm up brand data before you need it, so lookups return faster."""
        from .resources.utility import AsyncUtilityResourceWithRawResponse

        return AsyncUtilityResourceWithRawResponse(self._client.utility)

    @cached_property
    def monitors(self) -> monitors.AsyncMonitorsResourceWithRawResponse:
        """
        Watch pages, sitemaps, searches, and site data, and get alerted when something changes.
        """
        from .resources.monitors import AsyncMonitorsResourceWithRawResponse

        return AsyncMonitorsResourceWithRawResponse(self._client.monitors)

    @cached_property
    def batch(self) -> batch.AsyncBatchResourceWithRawResponse:
        """Scrape up to 100,000 URLs or crawl a whole site in one request."""
        from .resources.batch import AsyncBatchResourceWithRawResponse

        return AsyncBatchResourceWithRawResponse(self._client.batch)

    @cached_property
    def webhooks(self) -> webhooks.AsyncWebhooksResourceWithRawResponse:
        from .resources.webhooks import AsyncWebhooksResourceWithRawResponse

        return AsyncWebhooksResourceWithRawResponse(self._client.webhooks)

    @cached_property
    def people(self) -> people.AsyncPeopleResourceWithRawResponse:
        """
        Search 1 billion people, or turn a work email or profile URL into a full professional profile.
        """
        from .resources.people import AsyncPeopleResourceWithRawResponse

        return AsyncPeopleResourceWithRawResponse(self._client.people)

    @cached_property
    def news(self) -> news.AsyncNewsResourceWithRawResponse:
        """Search live and historical news from publishers worldwide."""
        from .resources.news import AsyncNewsResourceWithRawResponse

        return AsyncNewsResourceWithRawResponse(self._client.news)

    @cached_property
    def scholar(self) -> scholar.AsyncScholarResourceWithRawResponse:
        """
        Search research papers from arXiv, Europe PMC, bioRxiv, medRxiv, ChemRxiv and PubMed.
        """
        from .resources.scholar import AsyncScholarResourceWithRawResponse

        return AsyncScholarResourceWithRawResponse(self._client.scholar)

    @cached_property
    def logs(self) -> logs.AsyncLogsResourceWithRawResponse:
        """See what your organization sent, what came back, and what it cost."""
        from .resources.logs import AsyncLogsResourceWithRawResponse

        return AsyncLogsResourceWithRawResponse(self._client.logs)

    @cached_property
    def browser(self) -> browser.AsyncBrowserResourceWithRawResponse:
        from .resources.browser import AsyncBrowserResourceWithRawResponse

        return AsyncBrowserResourceWithRawResponse(self._client.browser)

    @cached_property
    def feedback(self) -> feedback.AsyncFeedbackResourceWithRawResponse:
        """
        Report bugs, wrong results, and docs mismatches straight to the Context.dev team.
        """
        from .resources.feedback import AsyncFeedbackResourceWithRawResponse

        return AsyncFeedbackResourceWithRawResponse(self._client.feedback)


class ContextDevWithStreamedResponse:
    _client: ContextDev

    def __init__(self, client: ContextDev) -> None:
        self._client = client

        self.search = to_streamed_response_wrapper(
            client.search,
        )

    @cached_property
    def agent(self) -> agent.AgentResourceWithStreamingResponse:
        """Give an agent a task and collect an answer or a list as it researches the web."""
        from .resources.agent import AgentResourceWithStreamingResponse

        return AgentResourceWithStreamingResponse(self._client.agent)

    @cached_property
    def parse(self) -> parse.ParseResourceWithStreamingResponse:
        """
        Turn PDFs, Word, Excel, PowerPoint, and 40+ other file types into clean Markdown.
        """
        from .resources.parse import ParseResourceWithStreamingResponse

        return ParseResourceWithStreamingResponse(self._client.parse)

    @cached_property
    def web(self) -> web.WebResourceWithStreamingResponse:
        from .resources.web import WebResourceWithStreamingResponse

        return WebResourceWithStreamingResponse(self._client.web)

    @cached_property
    def brand(self) -> brand.BrandResourceWithStreamingResponse:
        """
        Get a company's logos, colors, fonts, website styles, and social links from a single identifier.
        """
        from .resources.brand import BrandResourceWithStreamingResponse

        return BrandResourceWithStreamingResponse(self._client.brand)

    @cached_property
    def industry(self) -> industry.IndustryResourceWithStreamingResponse:
        """Turn websites into structured data, competitor lists, and font files."""
        from .resources.industry import IndustryResourceWithStreamingResponse

        return IndustryResourceWithStreamingResponse(self._client.industry)

    @cached_property
    def utility(self) -> utility.UtilityResourceWithStreamingResponse:
        """Warm up brand data before you need it, so lookups return faster."""
        from .resources.utility import UtilityResourceWithStreamingResponse

        return UtilityResourceWithStreamingResponse(self._client.utility)

    @cached_property
    def monitors(self) -> monitors.MonitorsResourceWithStreamingResponse:
        """
        Watch pages, sitemaps, searches, and site data, and get alerted when something changes.
        """
        from .resources.monitors import MonitorsResourceWithStreamingResponse

        return MonitorsResourceWithStreamingResponse(self._client.monitors)

    @cached_property
    def batch(self) -> batch.BatchResourceWithStreamingResponse:
        """Scrape up to 100,000 URLs or crawl a whole site in one request."""
        from .resources.batch import BatchResourceWithStreamingResponse

        return BatchResourceWithStreamingResponse(self._client.batch)

    @cached_property
    def webhooks(self) -> webhooks.WebhooksResourceWithStreamingResponse:
        from .resources.webhooks import WebhooksResourceWithStreamingResponse

        return WebhooksResourceWithStreamingResponse(self._client.webhooks)

    @cached_property
    def people(self) -> people.PeopleResourceWithStreamingResponse:
        """
        Search 1 billion people, or turn a work email or profile URL into a full professional profile.
        """
        from .resources.people import PeopleResourceWithStreamingResponse

        return PeopleResourceWithStreamingResponse(self._client.people)

    @cached_property
    def news(self) -> news.NewsResourceWithStreamingResponse:
        """Search live and historical news from publishers worldwide."""
        from .resources.news import NewsResourceWithStreamingResponse

        return NewsResourceWithStreamingResponse(self._client.news)

    @cached_property
    def scholar(self) -> scholar.ScholarResourceWithStreamingResponse:
        """
        Search research papers from arXiv, Europe PMC, bioRxiv, medRxiv, ChemRxiv and PubMed.
        """
        from .resources.scholar import ScholarResourceWithStreamingResponse

        return ScholarResourceWithStreamingResponse(self._client.scholar)

    @cached_property
    def logs(self) -> logs.LogsResourceWithStreamingResponse:
        """See what your organization sent, what came back, and what it cost."""
        from .resources.logs import LogsResourceWithStreamingResponse

        return LogsResourceWithStreamingResponse(self._client.logs)

    @cached_property
    def browser(self) -> browser.BrowserResourceWithStreamingResponse:
        from .resources.browser import BrowserResourceWithStreamingResponse

        return BrowserResourceWithStreamingResponse(self._client.browser)

    @cached_property
    def feedback(self) -> feedback.FeedbackResourceWithStreamingResponse:
        """
        Report bugs, wrong results, and docs mismatches straight to the Context.dev team.
        """
        from .resources.feedback import FeedbackResourceWithStreamingResponse

        return FeedbackResourceWithStreamingResponse(self._client.feedback)


class AsyncContextDevWithStreamedResponse:
    _client: AsyncContextDev

    def __init__(self, client: AsyncContextDev) -> None:
        self._client = client

        self.search = async_to_streamed_response_wrapper(
            client.search,
        )

    @cached_property
    def agent(self) -> agent.AsyncAgentResourceWithStreamingResponse:
        """Give an agent a task and collect an answer or a list as it researches the web."""
        from .resources.agent import AsyncAgentResourceWithStreamingResponse

        return AsyncAgentResourceWithStreamingResponse(self._client.agent)

    @cached_property
    def parse(self) -> parse.AsyncParseResourceWithStreamingResponse:
        """
        Turn PDFs, Word, Excel, PowerPoint, and 40+ other file types into clean Markdown.
        """
        from .resources.parse import AsyncParseResourceWithStreamingResponse

        return AsyncParseResourceWithStreamingResponse(self._client.parse)

    @cached_property
    def web(self) -> web.AsyncWebResourceWithStreamingResponse:
        from .resources.web import AsyncWebResourceWithStreamingResponse

        return AsyncWebResourceWithStreamingResponse(self._client.web)

    @cached_property
    def brand(self) -> brand.AsyncBrandResourceWithStreamingResponse:
        """
        Get a company's logos, colors, fonts, website styles, and social links from a single identifier.
        """
        from .resources.brand import AsyncBrandResourceWithStreamingResponse

        return AsyncBrandResourceWithStreamingResponse(self._client.brand)

    @cached_property
    def industry(self) -> industry.AsyncIndustryResourceWithStreamingResponse:
        """Turn websites into structured data, competitor lists, and font files."""
        from .resources.industry import AsyncIndustryResourceWithStreamingResponse

        return AsyncIndustryResourceWithStreamingResponse(self._client.industry)

    @cached_property
    def utility(self) -> utility.AsyncUtilityResourceWithStreamingResponse:
        """Warm up brand data before you need it, so lookups return faster."""
        from .resources.utility import AsyncUtilityResourceWithStreamingResponse

        return AsyncUtilityResourceWithStreamingResponse(self._client.utility)

    @cached_property
    def monitors(self) -> monitors.AsyncMonitorsResourceWithStreamingResponse:
        """
        Watch pages, sitemaps, searches, and site data, and get alerted when something changes.
        """
        from .resources.monitors import AsyncMonitorsResourceWithStreamingResponse

        return AsyncMonitorsResourceWithStreamingResponse(self._client.monitors)

    @cached_property
    def batch(self) -> batch.AsyncBatchResourceWithStreamingResponse:
        """Scrape up to 100,000 URLs or crawl a whole site in one request."""
        from .resources.batch import AsyncBatchResourceWithStreamingResponse

        return AsyncBatchResourceWithStreamingResponse(self._client.batch)

    @cached_property
    def webhooks(self) -> webhooks.AsyncWebhooksResourceWithStreamingResponse:
        from .resources.webhooks import AsyncWebhooksResourceWithStreamingResponse

        return AsyncWebhooksResourceWithStreamingResponse(self._client.webhooks)

    @cached_property
    def people(self) -> people.AsyncPeopleResourceWithStreamingResponse:
        """
        Search 1 billion people, or turn a work email or profile URL into a full professional profile.
        """
        from .resources.people import AsyncPeopleResourceWithStreamingResponse

        return AsyncPeopleResourceWithStreamingResponse(self._client.people)

    @cached_property
    def news(self) -> news.AsyncNewsResourceWithStreamingResponse:
        """Search live and historical news from publishers worldwide."""
        from .resources.news import AsyncNewsResourceWithStreamingResponse

        return AsyncNewsResourceWithStreamingResponse(self._client.news)

    @cached_property
    def scholar(self) -> scholar.AsyncScholarResourceWithStreamingResponse:
        """
        Search research papers from arXiv, Europe PMC, bioRxiv, medRxiv, ChemRxiv and PubMed.
        """
        from .resources.scholar import AsyncScholarResourceWithStreamingResponse

        return AsyncScholarResourceWithStreamingResponse(self._client.scholar)

    @cached_property
    def logs(self) -> logs.AsyncLogsResourceWithStreamingResponse:
        """See what your organization sent, what came back, and what it cost."""
        from .resources.logs import AsyncLogsResourceWithStreamingResponse

        return AsyncLogsResourceWithStreamingResponse(self._client.logs)

    @cached_property
    def browser(self) -> browser.AsyncBrowserResourceWithStreamingResponse:
        from .resources.browser import AsyncBrowserResourceWithStreamingResponse

        return AsyncBrowserResourceWithStreamingResponse(self._client.browser)

    @cached_property
    def feedback(self) -> feedback.AsyncFeedbackResourceWithStreamingResponse:
        """
        Report bugs, wrong results, and docs mismatches straight to the Context.dev team.
        """
        from .resources.feedback import AsyncFeedbackResourceWithStreamingResponse

        return AsyncFeedbackResourceWithStreamingResponse(self._client.feedback)


Client = ContextDev

AsyncClient = AsyncContextDev
