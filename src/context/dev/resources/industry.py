# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing_extensions import Literal

import httpx

from ..types import industry_retrieve_sic_params, industry_retrieve_naics_params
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
from ..types.industry_retrieve_sic_response import IndustryRetrieveSicResponse
from ..types.industry_retrieve_naics_response import IndustryRetrieveNaicsResponse

__all__ = ["IndustryResource", "AsyncIndustryResource"]


class IndustryResource(SyncAPIResource):
    """Turn websites into structured data, competitor lists, and font files."""

    @cached_property
    def with_raw_response(self) -> IndustryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return IndustryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IndustryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return IndustryResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    def retrieve_naics(
        self,
        *,
        input: str,
        max_results: int | Omit = omit,
        min_results: int | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        timeout_opts: industry_retrieve_naics_params.TimeoutOpts | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IndustryRetrieveNaicsResponse:
        """
        Turn a company's domain or name into NAICS industry codes, with a confidence
        level for each.

        Args:
          input: Domain or name of the company to classify.

          max_results: Maximum number of codes to return, from 1 to 10. Defaults to 5.

          min_results: Minimum number of codes to return. Defaults to 1.

          tags: Comma-separated labels, such as `production,team-alpha`. Filter usage and logs
              by them.

          timeout_opts: How long to wait, and what to return when time runs out.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/web/naics",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "input": input,
                        "max_results": max_results,
                        "min_results": min_results,
                        "tags": tags,
                        "timeout_opts": timeout_opts,
                        "zdr": zdr,
                    },
                    industry_retrieve_naics_params.IndustryRetrieveNaicsParams,
                ),
            ),
            cast_to=IndustryRetrieveNaicsResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def retrieve_sic(
        self,
        *,
        input: str,
        max_results: int | Omit = omit,
        min_results: int | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        timeout_opts: industry_retrieve_sic_params.TimeoutOpts | Omit = omit,
        type: Literal["original_sic", "latest_sec"] | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IndustryRetrieveSicResponse:
        """
        Turn a company's domain or name into SIC industry codes, with a confidence level
        for each. Choose the original 1987 codes or the latest SEC list.

        Args:
          input: Domain or name of the company to classify.

          max_results: Maximum number of codes to return, from 1 to 10. Defaults to 5.

          min_results: Minimum number of codes to return. Defaults to 1.

          tags: Comma-separated labels, such as `production,team-alpha`. Filter usage and logs
              by them.

          timeout_opts: How long to wait, and what to return when time runs out.

          type: SIC list to use: `original_sic` (1987) or `latest_sec` (the current SEC list).

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/web/sic",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "input": input,
                        "max_results": max_results,
                        "min_results": min_results,
                        "tags": tags,
                        "timeout_opts": timeout_opts,
                        "type": type,
                        "zdr": zdr,
                    },
                    industry_retrieve_sic_params.IndustryRetrieveSicParams,
                ),
            ),
            cast_to=IndustryRetrieveSicResponse,
        )


class AsyncIndustryResource(AsyncAPIResource):
    """Turn websites into structured data, competitor lists, and font files."""

    @cached_property
    def with_raw_response(self) -> AsyncIndustryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncIndustryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIndustryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return AsyncIndustryResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    async def retrieve_naics(
        self,
        *,
        input: str,
        max_results: int | Omit = omit,
        min_results: int | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        timeout_opts: industry_retrieve_naics_params.TimeoutOpts | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IndustryRetrieveNaicsResponse:
        """
        Turn a company's domain or name into NAICS industry codes, with a confidence
        level for each.

        Args:
          input: Domain or name of the company to classify.

          max_results: Maximum number of codes to return, from 1 to 10. Defaults to 5.

          min_results: Minimum number of codes to return. Defaults to 1.

          tags: Comma-separated labels, such as `production,team-alpha`. Filter usage and logs
              by them.

          timeout_opts: How long to wait, and what to return when time runs out.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/web/naics",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "input": input,
                        "max_results": max_results,
                        "min_results": min_results,
                        "tags": tags,
                        "timeout_opts": timeout_opts,
                        "zdr": zdr,
                    },
                    industry_retrieve_naics_params.IndustryRetrieveNaicsParams,
                ),
            ),
            cast_to=IndustryRetrieveNaicsResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def retrieve_sic(
        self,
        *,
        input: str,
        max_results: int | Omit = omit,
        min_results: int | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        timeout_opts: industry_retrieve_sic_params.TimeoutOpts | Omit = omit,
        type: Literal["original_sic", "latest_sec"] | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IndustryRetrieveSicResponse:
        """
        Turn a company's domain or name into SIC industry codes, with a confidence level
        for each. Choose the original 1987 codes or the latest SEC list.

        Args:
          input: Domain or name of the company to classify.

          max_results: Maximum number of codes to return, from 1 to 10. Defaults to 5.

          min_results: Minimum number of codes to return. Defaults to 1.

          tags: Comma-separated labels, such as `production,team-alpha`. Filter usage and logs
              by them.

          timeout_opts: How long to wait, and what to return when time runs out.

          type: SIC list to use: `original_sic` (1987) or `latest_sec` (the current SEC list).

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/web/sic",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "input": input,
                        "max_results": max_results,
                        "min_results": min_results,
                        "tags": tags,
                        "timeout_opts": timeout_opts,
                        "type": type,
                        "zdr": zdr,
                    },
                    industry_retrieve_sic_params.IndustryRetrieveSicParams,
                ),
            ),
            cast_to=IndustryRetrieveSicResponse,
        )


class IndustryResourceWithRawResponse:
    def __init__(self, industry: IndustryResource) -> None:
        self._industry = industry

        self.retrieve_naics = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                industry.retrieve_naics,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_sic = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                industry.retrieve_sic,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncIndustryResourceWithRawResponse:
    def __init__(self, industry: AsyncIndustryResource) -> None:
        self._industry = industry

        self.retrieve_naics = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                industry.retrieve_naics,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_sic = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                industry.retrieve_sic,  # pyright: ignore[reportDeprecated],
            )
        )


class IndustryResourceWithStreamingResponse:
    def __init__(self, industry: IndustryResource) -> None:
        self._industry = industry

        self.retrieve_naics = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                industry.retrieve_naics,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_sic = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                industry.retrieve_sic,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncIndustryResourceWithStreamingResponse:
    def __init__(self, industry: AsyncIndustryResource) -> None:
        self._industry = industry

        self.retrieve_naics = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                industry.retrieve_naics,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_sic = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                industry.retrieve_sic,  # pyright: ignore[reportDeprecated],
            )
        )
