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
        Pass `api_key=""` to construct an explicitly keyless client even when `CONTEXT_DEV_API_KEY` is set.
        """
        explicit_keyless = api_key is not None and not api_key.strip()
        if api_key is None:
            api_key = os.environ.get("CONTEXT_DEV_API_KEY")
        if api_key is not None and not api_key.strip():
            api_key = None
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
                    key = line[:colon].strip()
                    if explicit_keyless and key.lower() == "authorization":
                        continue
                    parsed[key] = line[colon + 1 :].strip()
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
    def parse(self) -> ParseResource:
        """Convert uploaded files, such as PDFs and Office documents, into Markdown."""
        from .resources.parse import ParseResource

        return ParseResource(self)

    @cached_property
    def web(self) -> WebResource:
        from .resources.web import WebResource

        return WebResource(self)

    @cached_property
    def brand(self) -> BrandResource:
        """
        Get a brand's logos, colors, styleguide, company details, and social links, or find brands by name or domain.
        """
        from .resources.brand import BrandResource

        return BrandResource(self)

    @cached_property
    def industry(self) -> IndustryResource:
        """Extract structured data, competitors, and fonts from any website."""
        from .resources.industry import IndustryResource

        return IndustryResource(self)

    @cached_property
    def utility(self) -> UtilityResource:
        """Prefetch brand and styleguide data so later lookups return sooner."""
        from .resources.utility import UtilityResource

        return UtilityResource(self)

    @cached_property
    def monitors(self) -> MonitorsResource:
        """Watch websites on a schedule for exact or meaningful changes."""
        from .resources.monitors import MonitorsResource

        return MonitorsResource(self)

    @cached_property
    def batch(self) -> BatchResource:
        """Scrape up to 100,000 URLs or crawl a site asynchronously."""
        from .resources.batch import BatchResource

        return BatchResource(self)

    @cached_property
    def webhooks(self) -> WebhooksResource:
        from .resources.webhooks import WebhooksResource

        return WebhooksResource(self)

    @cached_property
    def people(self) -> PeopleResource:
        """
        Enrich a person from identity clues, or find people with a natural-language query.
        """
        from .resources.people import PeopleResource

        return PeopleResource(self)

    @cached_property
    def news(self) -> NewsResource:
        """Search live and historical news by company or with a natural-language query."""
        from .resources.news import NewsResource

        return NewsResource(self)

    @cached_property
    def scholar(self) -> ScholarResource:
        """Search full-text academic papers from arXiv and Europe PMC."""
        from .resources.scholar import ScholarResource

        return ScholarResource(self)

    @cached_property
    def logs(self) -> LogsResource:
        """
        Inspect your organization's API requests, including retained inputs and responses.
        """
        from .resources.logs import LogsResource

        return LogsResource(self)

    @cached_property
    def browser(self) -> BrowserResource:
        from .resources.browser import BrowserResource

        return BrowserResource(self)

    @cached_property
    def feedback(self) -> FeedbackResource:
        """Report bugs, wrong results, and docs mismatches to the Context.dev team."""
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
        if not api_key or not api_key.strip():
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

        explicit_keyless = api_key is not None and not api_key.strip()
        headers = self._custom_headers
        if explicit_keyless:
            headers = {k: v for k, v in headers.items() if k.lower() != "authorization"}
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        if api_key is None:
            next_api_key = "" if self.api_key is None else self.api_key
        elif explicit_keyless:
            next_api_key = ""
        else:
            next_api_key = api_key

        http_client = http_client or self._client
        return self.__class__(
            api_key=next_api_key,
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
        """One endpoint for the web, news, research papers, people, and companies.

        Pick
        where to search with `index.id`, add that index's filters, and get ranked links
        back. Each result can include company, person, and paper records. A `self`
        record describes the result. A `mention` describes a person, company, or paper
        it references.

        Each 10 results cost 1 credit on `web`, `news`, and `scholar`, 10 on `people`
        (50 in `ultra` mode), and 2 on `companies` (10 in `ultra` mode). Highlights add
        1 credit per 10 results.

        Page with `cursor` and `next_cursor` on every index but `web`, which returns up
        to 100 results in one page.

        Basic `web` searches, up to 10 results without highlights, also work without an
        API key, with rate limits. The other indexes and highlights need an API key.

        Args:
          query: What to search for, in plain language.

          cursor: Send the previous page's `next_cursor` with the same `query`, `index`, and
              `limit` to fetch the next page.

          index: Where to search. `id` picks the index; the other fields are that index's
              filters. Defaults to `{ "id": "web" }`.

          limit: Results per page.

          policies: Access policy IDs to apply; each URL must pass all of them. Requires access
              policies enabled for your organization; otherwise returns
              `ACCESS_POLICIES_NOT_ENABLED`.

          tags: Labels for this request. Filter usage and request logs by them in the dashboard
              or with `GET /org/logs`.

          timeout_opts: Request deadline. The request fails with 408 when it passes.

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
        Pass `api_key=""` to construct an explicitly keyless client even when `CONTEXT_DEV_API_KEY` is set.
        """
        explicit_keyless = api_key is not None and not api_key.strip()
        if api_key is None:
            api_key = os.environ.get("CONTEXT_DEV_API_KEY")
        if api_key is not None and not api_key.strip():
            api_key = None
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
                    key = line[:colon].strip()
                    if explicit_keyless and key.lower() == "authorization":
                        continue
                    parsed[key] = line[colon + 1 :].strip()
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
    def parse(self) -> AsyncParseResource:
        """Convert uploaded files, such as PDFs and Office documents, into Markdown."""
        from .resources.parse import AsyncParseResource

        return AsyncParseResource(self)

    @cached_property
    def web(self) -> AsyncWebResource:
        from .resources.web import AsyncWebResource

        return AsyncWebResource(self)

    @cached_property
    def brand(self) -> AsyncBrandResource:
        """
        Get a brand's logos, colors, styleguide, company details, and social links, or find brands by name or domain.
        """
        from .resources.brand import AsyncBrandResource

        return AsyncBrandResource(self)

    @cached_property
    def industry(self) -> AsyncIndustryResource:
        """Extract structured data, competitors, and fonts from any website."""
        from .resources.industry import AsyncIndustryResource

        return AsyncIndustryResource(self)

    @cached_property
    def utility(self) -> AsyncUtilityResource:
        """Prefetch brand and styleguide data so later lookups return sooner."""
        from .resources.utility import AsyncUtilityResource

        return AsyncUtilityResource(self)

    @cached_property
    def monitors(self) -> AsyncMonitorsResource:
        """Watch websites on a schedule for exact or meaningful changes."""
        from .resources.monitors import AsyncMonitorsResource

        return AsyncMonitorsResource(self)

    @cached_property
    def batch(self) -> AsyncBatchResource:
        """Scrape up to 100,000 URLs or crawl a site asynchronously."""
        from .resources.batch import AsyncBatchResource

        return AsyncBatchResource(self)

    @cached_property
    def webhooks(self) -> AsyncWebhooksResource:
        from .resources.webhooks import AsyncWebhooksResource

        return AsyncWebhooksResource(self)

    @cached_property
    def people(self) -> AsyncPeopleResource:
        """
        Enrich a person from identity clues, or find people with a natural-language query.
        """
        from .resources.people import AsyncPeopleResource

        return AsyncPeopleResource(self)

    @cached_property
    def news(self) -> AsyncNewsResource:
        """Search live and historical news by company or with a natural-language query."""
        from .resources.news import AsyncNewsResource

        return AsyncNewsResource(self)

    @cached_property
    def scholar(self) -> AsyncScholarResource:
        """Search full-text academic papers from arXiv and Europe PMC."""
        from .resources.scholar import AsyncScholarResource

        return AsyncScholarResource(self)

    @cached_property
    def logs(self) -> AsyncLogsResource:
        """
        Inspect your organization's API requests, including retained inputs and responses.
        """
        from .resources.logs import AsyncLogsResource

        return AsyncLogsResource(self)

    @cached_property
    def browser(self) -> AsyncBrowserResource:
        from .resources.browser import AsyncBrowserResource

        return AsyncBrowserResource(self)

    @cached_property
    def feedback(self) -> AsyncFeedbackResource:
        """Report bugs, wrong results, and docs mismatches to the Context.dev team."""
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
        if not api_key or not api_key.strip():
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

        explicit_keyless = api_key is not None and not api_key.strip()
        headers = self._custom_headers
        if explicit_keyless:
            headers = {k: v for k, v in headers.items() if k.lower() != "authorization"}
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        if api_key is None:
            next_api_key = "" if self.api_key is None else self.api_key
        elif explicit_keyless:
            next_api_key = ""
        else:
            next_api_key = api_key

        http_client = http_client or self._client
        return self.__class__(
            api_key=next_api_key,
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
        """One endpoint for the web, news, research papers, people, and companies.

        Pick
        where to search with `index.id`, add that index's filters, and get ranked links
        back. Each result can include company, person, and paper records. A `self`
        record describes the result. A `mention` describes a person, company, or paper
        it references.

        Each 10 results cost 1 credit on `web`, `news`, and `scholar`, 10 on `people`
        (50 in `ultra` mode), and 2 on `companies` (10 in `ultra` mode). Highlights add
        1 credit per 10 results.

        Page with `cursor` and `next_cursor` on every index but `web`, which returns up
        to 100 results in one page.

        Basic `web` searches, up to 10 results without highlights, also work without an
        API key, with rate limits. The other indexes and highlights need an API key.

        Args:
          query: What to search for, in plain language.

          cursor: Send the previous page's `next_cursor` with the same `query`, `index`, and
              `limit` to fetch the next page.

          index: Where to search. `id` picks the index; the other fields are that index's
              filters. Defaults to `{ "id": "web" }`.

          limit: Results per page.

          policies: Access policy IDs to apply; each URL must pass all of them. Requires access
              policies enabled for your organization; otherwise returns
              `ACCESS_POLICIES_NOT_ENABLED`.

          tags: Labels for this request. Filter usage and request logs by them in the dashboard
              or with `GET /org/logs`.

          timeout_opts: Request deadline. The request fails with 408 when it passes.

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
    def parse(self) -> parse.ParseResourceWithRawResponse:
        """Convert uploaded files, such as PDFs and Office documents, into Markdown."""
        from .resources.parse import ParseResourceWithRawResponse

        return ParseResourceWithRawResponse(self._client.parse)

    @cached_property
    def web(self) -> web.WebResourceWithRawResponse:
        from .resources.web import WebResourceWithRawResponse

        return WebResourceWithRawResponse(self._client.web)

    @cached_property
    def brand(self) -> brand.BrandResourceWithRawResponse:
        """
        Get a brand's logos, colors, styleguide, company details, and social links, or find brands by name or domain.
        """
        from .resources.brand import BrandResourceWithRawResponse

        return BrandResourceWithRawResponse(self._client.brand)

    @cached_property
    def industry(self) -> industry.IndustryResourceWithRawResponse:
        """Extract structured data, competitors, and fonts from any website."""
        from .resources.industry import IndustryResourceWithRawResponse

        return IndustryResourceWithRawResponse(self._client.industry)

    @cached_property
    def utility(self) -> utility.UtilityResourceWithRawResponse:
        """Prefetch brand and styleguide data so later lookups return sooner."""
        from .resources.utility import UtilityResourceWithRawResponse

        return UtilityResourceWithRawResponse(self._client.utility)

    @cached_property
    def monitors(self) -> monitors.MonitorsResourceWithRawResponse:
        """Watch websites on a schedule for exact or meaningful changes."""
        from .resources.monitors import MonitorsResourceWithRawResponse

        return MonitorsResourceWithRawResponse(self._client.monitors)

    @cached_property
    def batch(self) -> batch.BatchResourceWithRawResponse:
        """Scrape up to 100,000 URLs or crawl a site asynchronously."""
        from .resources.batch import BatchResourceWithRawResponse

        return BatchResourceWithRawResponse(self._client.batch)

    @cached_property
    def webhooks(self) -> webhooks.WebhooksResourceWithRawResponse:
        from .resources.webhooks import WebhooksResourceWithRawResponse

        return WebhooksResourceWithRawResponse(self._client.webhooks)

    @cached_property
    def people(self) -> people.PeopleResourceWithRawResponse:
        """
        Enrich a person from identity clues, or find people with a natural-language query.
        """
        from .resources.people import PeopleResourceWithRawResponse

        return PeopleResourceWithRawResponse(self._client.people)

    @cached_property
    def news(self) -> news.NewsResourceWithRawResponse:
        """Search live and historical news by company or with a natural-language query."""
        from .resources.news import NewsResourceWithRawResponse

        return NewsResourceWithRawResponse(self._client.news)

    @cached_property
    def scholar(self) -> scholar.ScholarResourceWithRawResponse:
        """Search full-text academic papers from arXiv and Europe PMC."""
        from .resources.scholar import ScholarResourceWithRawResponse

        return ScholarResourceWithRawResponse(self._client.scholar)

    @cached_property
    def logs(self) -> logs.LogsResourceWithRawResponse:
        """
        Inspect your organization's API requests, including retained inputs and responses.
        """
        from .resources.logs import LogsResourceWithRawResponse

        return LogsResourceWithRawResponse(self._client.logs)

    @cached_property
    def browser(self) -> browser.BrowserResourceWithRawResponse:
        from .resources.browser import BrowserResourceWithRawResponse

        return BrowserResourceWithRawResponse(self._client.browser)

    @cached_property
    def feedback(self) -> feedback.FeedbackResourceWithRawResponse:
        """Report bugs, wrong results, and docs mismatches to the Context.dev team."""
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
    def parse(self) -> parse.AsyncParseResourceWithRawResponse:
        """Convert uploaded files, such as PDFs and Office documents, into Markdown."""
        from .resources.parse import AsyncParseResourceWithRawResponse

        return AsyncParseResourceWithRawResponse(self._client.parse)

    @cached_property
    def web(self) -> web.AsyncWebResourceWithRawResponse:
        from .resources.web import AsyncWebResourceWithRawResponse

        return AsyncWebResourceWithRawResponse(self._client.web)

    @cached_property
    def brand(self) -> brand.AsyncBrandResourceWithRawResponse:
        """
        Get a brand's logos, colors, styleguide, company details, and social links, or find brands by name or domain.
        """
        from .resources.brand import AsyncBrandResourceWithRawResponse

        return AsyncBrandResourceWithRawResponse(self._client.brand)

    @cached_property
    def industry(self) -> industry.AsyncIndustryResourceWithRawResponse:
        """Extract structured data, competitors, and fonts from any website."""
        from .resources.industry import AsyncIndustryResourceWithRawResponse

        return AsyncIndustryResourceWithRawResponse(self._client.industry)

    @cached_property
    def utility(self) -> utility.AsyncUtilityResourceWithRawResponse:
        """Prefetch brand and styleguide data so later lookups return sooner."""
        from .resources.utility import AsyncUtilityResourceWithRawResponse

        return AsyncUtilityResourceWithRawResponse(self._client.utility)

    @cached_property
    def monitors(self) -> monitors.AsyncMonitorsResourceWithRawResponse:
        """Watch websites on a schedule for exact or meaningful changes."""
        from .resources.monitors import AsyncMonitorsResourceWithRawResponse

        return AsyncMonitorsResourceWithRawResponse(self._client.monitors)

    @cached_property
    def batch(self) -> batch.AsyncBatchResourceWithRawResponse:
        """Scrape up to 100,000 URLs or crawl a site asynchronously."""
        from .resources.batch import AsyncBatchResourceWithRawResponse

        return AsyncBatchResourceWithRawResponse(self._client.batch)

    @cached_property
    def webhooks(self) -> webhooks.AsyncWebhooksResourceWithRawResponse:
        from .resources.webhooks import AsyncWebhooksResourceWithRawResponse

        return AsyncWebhooksResourceWithRawResponse(self._client.webhooks)

    @cached_property
    def people(self) -> people.AsyncPeopleResourceWithRawResponse:
        """
        Enrich a person from identity clues, or find people with a natural-language query.
        """
        from .resources.people import AsyncPeopleResourceWithRawResponse

        return AsyncPeopleResourceWithRawResponse(self._client.people)

    @cached_property
    def news(self) -> news.AsyncNewsResourceWithRawResponse:
        """Search live and historical news by company or with a natural-language query."""
        from .resources.news import AsyncNewsResourceWithRawResponse

        return AsyncNewsResourceWithRawResponse(self._client.news)

    @cached_property
    def scholar(self) -> scholar.AsyncScholarResourceWithRawResponse:
        """Search full-text academic papers from arXiv and Europe PMC."""
        from .resources.scholar import AsyncScholarResourceWithRawResponse

        return AsyncScholarResourceWithRawResponse(self._client.scholar)

    @cached_property
    def logs(self) -> logs.AsyncLogsResourceWithRawResponse:
        """
        Inspect your organization's API requests, including retained inputs and responses.
        """
        from .resources.logs import AsyncLogsResourceWithRawResponse

        return AsyncLogsResourceWithRawResponse(self._client.logs)

    @cached_property
    def browser(self) -> browser.AsyncBrowserResourceWithRawResponse:
        from .resources.browser import AsyncBrowserResourceWithRawResponse

        return AsyncBrowserResourceWithRawResponse(self._client.browser)

    @cached_property
    def feedback(self) -> feedback.AsyncFeedbackResourceWithRawResponse:
        """Report bugs, wrong results, and docs mismatches to the Context.dev team."""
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
    def parse(self) -> parse.ParseResourceWithStreamingResponse:
        """Convert uploaded files, such as PDFs and Office documents, into Markdown."""
        from .resources.parse import ParseResourceWithStreamingResponse

        return ParseResourceWithStreamingResponse(self._client.parse)

    @cached_property
    def web(self) -> web.WebResourceWithStreamingResponse:
        from .resources.web import WebResourceWithStreamingResponse

        return WebResourceWithStreamingResponse(self._client.web)

    @cached_property
    def brand(self) -> brand.BrandResourceWithStreamingResponse:
        """
        Get a brand's logos, colors, styleguide, company details, and social links, or find brands by name or domain.
        """
        from .resources.brand import BrandResourceWithStreamingResponse

        return BrandResourceWithStreamingResponse(self._client.brand)

    @cached_property
    def industry(self) -> industry.IndustryResourceWithStreamingResponse:
        """Extract structured data, competitors, and fonts from any website."""
        from .resources.industry import IndustryResourceWithStreamingResponse

        return IndustryResourceWithStreamingResponse(self._client.industry)

    @cached_property
    def utility(self) -> utility.UtilityResourceWithStreamingResponse:
        """Prefetch brand and styleguide data so later lookups return sooner."""
        from .resources.utility import UtilityResourceWithStreamingResponse

        return UtilityResourceWithStreamingResponse(self._client.utility)

    @cached_property
    def monitors(self) -> monitors.MonitorsResourceWithStreamingResponse:
        """Watch websites on a schedule for exact or meaningful changes."""
        from .resources.monitors import MonitorsResourceWithStreamingResponse

        return MonitorsResourceWithStreamingResponse(self._client.monitors)

    @cached_property
    def batch(self) -> batch.BatchResourceWithStreamingResponse:
        """Scrape up to 100,000 URLs or crawl a site asynchronously."""
        from .resources.batch import BatchResourceWithStreamingResponse

        return BatchResourceWithStreamingResponse(self._client.batch)

    @cached_property
    def webhooks(self) -> webhooks.WebhooksResourceWithStreamingResponse:
        from .resources.webhooks import WebhooksResourceWithStreamingResponse

        return WebhooksResourceWithStreamingResponse(self._client.webhooks)

    @cached_property
    def people(self) -> people.PeopleResourceWithStreamingResponse:
        """
        Enrich a person from identity clues, or find people with a natural-language query.
        """
        from .resources.people import PeopleResourceWithStreamingResponse

        return PeopleResourceWithStreamingResponse(self._client.people)

    @cached_property
    def news(self) -> news.NewsResourceWithStreamingResponse:
        """Search live and historical news by company or with a natural-language query."""
        from .resources.news import NewsResourceWithStreamingResponse

        return NewsResourceWithStreamingResponse(self._client.news)

    @cached_property
    def scholar(self) -> scholar.ScholarResourceWithStreamingResponse:
        """Search full-text academic papers from arXiv and Europe PMC."""
        from .resources.scholar import ScholarResourceWithStreamingResponse

        return ScholarResourceWithStreamingResponse(self._client.scholar)

    @cached_property
    def logs(self) -> logs.LogsResourceWithStreamingResponse:
        """
        Inspect your organization's API requests, including retained inputs and responses.
        """
        from .resources.logs import LogsResourceWithStreamingResponse

        return LogsResourceWithStreamingResponse(self._client.logs)

    @cached_property
    def browser(self) -> browser.BrowserResourceWithStreamingResponse:
        from .resources.browser import BrowserResourceWithStreamingResponse

        return BrowserResourceWithStreamingResponse(self._client.browser)

    @cached_property
    def feedback(self) -> feedback.FeedbackResourceWithStreamingResponse:
        """Report bugs, wrong results, and docs mismatches to the Context.dev team."""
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
    def parse(self) -> parse.AsyncParseResourceWithStreamingResponse:
        """Convert uploaded files, such as PDFs and Office documents, into Markdown."""
        from .resources.parse import AsyncParseResourceWithStreamingResponse

        return AsyncParseResourceWithStreamingResponse(self._client.parse)

    @cached_property
    def web(self) -> web.AsyncWebResourceWithStreamingResponse:
        from .resources.web import AsyncWebResourceWithStreamingResponse

        return AsyncWebResourceWithStreamingResponse(self._client.web)

    @cached_property
    def brand(self) -> brand.AsyncBrandResourceWithStreamingResponse:
        """
        Get a brand's logos, colors, styleguide, company details, and social links, or find brands by name or domain.
        """
        from .resources.brand import AsyncBrandResourceWithStreamingResponse

        return AsyncBrandResourceWithStreamingResponse(self._client.brand)

    @cached_property
    def industry(self) -> industry.AsyncIndustryResourceWithStreamingResponse:
        """Extract structured data, competitors, and fonts from any website."""
        from .resources.industry import AsyncIndustryResourceWithStreamingResponse

        return AsyncIndustryResourceWithStreamingResponse(self._client.industry)

    @cached_property
    def utility(self) -> utility.AsyncUtilityResourceWithStreamingResponse:
        """Prefetch brand and styleguide data so later lookups return sooner."""
        from .resources.utility import AsyncUtilityResourceWithStreamingResponse

        return AsyncUtilityResourceWithStreamingResponse(self._client.utility)

    @cached_property
    def monitors(self) -> monitors.AsyncMonitorsResourceWithStreamingResponse:
        """Watch websites on a schedule for exact or meaningful changes."""
        from .resources.monitors import AsyncMonitorsResourceWithStreamingResponse

        return AsyncMonitorsResourceWithStreamingResponse(self._client.monitors)

    @cached_property
    def batch(self) -> batch.AsyncBatchResourceWithStreamingResponse:
        """Scrape up to 100,000 URLs or crawl a site asynchronously."""
        from .resources.batch import AsyncBatchResourceWithStreamingResponse

        return AsyncBatchResourceWithStreamingResponse(self._client.batch)

    @cached_property
    def webhooks(self) -> webhooks.AsyncWebhooksResourceWithStreamingResponse:
        from .resources.webhooks import AsyncWebhooksResourceWithStreamingResponse

        return AsyncWebhooksResourceWithStreamingResponse(self._client.webhooks)

    @cached_property
    def people(self) -> people.AsyncPeopleResourceWithStreamingResponse:
        """
        Enrich a person from identity clues, or find people with a natural-language query.
        """
        from .resources.people import AsyncPeopleResourceWithStreamingResponse

        return AsyncPeopleResourceWithStreamingResponse(self._client.people)

    @cached_property
    def news(self) -> news.AsyncNewsResourceWithStreamingResponse:
        """Search live and historical news by company or with a natural-language query."""
        from .resources.news import AsyncNewsResourceWithStreamingResponse

        return AsyncNewsResourceWithStreamingResponse(self._client.news)

    @cached_property
    def scholar(self) -> scholar.AsyncScholarResourceWithStreamingResponse:
        """Search full-text academic papers from arXiv and Europe PMC."""
        from .resources.scholar import AsyncScholarResourceWithStreamingResponse

        return AsyncScholarResourceWithStreamingResponse(self._client.scholar)

    @cached_property
    def logs(self) -> logs.AsyncLogsResourceWithStreamingResponse:
        """
        Inspect your organization's API requests, including retained inputs and responses.
        """
        from .resources.logs import AsyncLogsResourceWithStreamingResponse

        return AsyncLogsResourceWithStreamingResponse(self._client.logs)

    @cached_property
    def browser(self) -> browser.AsyncBrowserResourceWithStreamingResponse:
        from .resources.browser import AsyncBrowserResourceWithStreamingResponse

        return AsyncBrowserResourceWithStreamingResponse(self._client.browser)

    @cached_property
    def feedback(self) -> feedback.AsyncFeedbackResourceWithStreamingResponse:
        """Report bugs, wrong results, and docs mismatches to the Context.dev team."""
        from .resources.feedback import AsyncFeedbackResourceWithStreamingResponse

        return AsyncFeedbackResourceWithStreamingResponse(self._client.feedback)


Client = ContextDev

AsyncClient = AsyncContextDev
