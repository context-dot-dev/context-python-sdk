# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal

import httpx

from ..types import batch_list_params, batch_submit_params, batch_get_results_params, batch_set_storage_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.storage_param import StorageParam
from ..types.batch_list_response import BatchListResponse
from ..types.batch_cancel_response import BatchCancelResponse
from ..types.batch_delete_response import BatchDeleteResponse
from ..types.batch_submit_response import BatchSubmitResponse
from ..types.batch_retrieve_response import BatchRetrieveResponse
from ..types.batch_get_results_response import BatchGetResultsResponse
from ..types.batch_set_storage_response import BatchSetStorageResponse
from ..types.batch_clear_storage_response import BatchClearStorageResponse

__all__ = ["BatchResource", "AsyncBatchResource"]


class BatchResource(SyncAPIResource):
    """Scrape up to 100,000 URLs or crawl a whole site in one request."""

    @cached_property
    def with_raw_response(self) -> BatchResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return BatchResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BatchResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return BatchResourceWithStreamingResponse(self)

    def retrieve(
        self,
        batch_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchRetrieveResponse:
        """
        Track a batch as it runs: pages done, credits used, and download links when it
        finishes. Results are kept for 180 days.

        Args:
          batch_id: ID of the batch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return self._get(
            path_template("/batch/{batch_id}", batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchRetrieveResponse,
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        q: str | Omit = omit,
        search_type: Literal["exact", "prefix"] | Omit = omit,
        status: Literal["pending", "queued", "running", "cancelling", "completed", "cancelled", "failed"] | Omit = omit,
        tags: Union[str, SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchListResponse:
        """See every batch you've run, newest first.

        Filter by status or tag, or search by
        ID, start URL, or domain.

        Args:
          cursor: Cursor from the previous page's `next_cursor`. Omit for the first page.

          limit: Maximum number of batches to return per page.

          q: Text to search for in batch IDs, start URLs, sitemap domains, and tags.

          search_type: How `q` matches. `prefix` (default) matches the start of a term, for search as
              you type. `exact` matches whole terms.

          status: Filter by batch status.

          tags: Comma-separated tags. Returns batches that have any of them.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/batch/list",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "q": q,
                        "search_type": search_type,
                        "status": status,
                        "tags": tags,
                    },
                    batch_list_params.BatchListParams,
                ),
            ),
            cast_to=BatchListResponse,
        )

    def delete(
        self,
        batch_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchDeleteResponse:
        """Permanently delete a finished batch and its results.

        Its webhook deliveries can
        no longer be retried.

        Args:
          batch_id: ID of the batch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return self._delete(
            path_template("/batch/{batch_id}", batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchDeleteResponse,
        )

    def cancel(
        self,
        batch_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchCancelResponse:
        """Stop a batch and get your unused credits back.

        Pages already in progress finish
        first.

        Args:
          batch_id: ID of the batch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return self._post(
            path_template("/batch/{batch_id}/cancel", batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchCancelResponse,
        )

    def clear_storage(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchClearStorageResponse:
        """Remove the organization default.

        Batches can still specify their own `storage`.
        This leaves files in S3 and destinations for already prepared batches unchanged.
        Requires `batches:write`.
        """
        return self._delete(
            "/batch/storage",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchClearStorageResponse,
        )

    def get_results(
        self,
        batch_id: str,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchGetResultsResponse:
        """
        Read a finished batch's results as JSON, page by page, in the same shape as
        `POST /web/scrape`. Results are kept for 180 days.

        Args:
          batch_id: ID of the batch.

          cursor: Cursor from the previous page's `next_cursor`. Omit for the first page.

          limit: Maximum number of results to return per page. Pages can hold fewer to stay under
              about 8 MB, so rely on `next_cursor`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return self._get(
            path_template("/batch/{batch_id}/results", batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                    },
                    batch_get_results_params.BatchGetResultsParams,
                ),
            ),
            cast_to=BatchGetResultsResponse,
        )

    def set_storage(
        self,
        *,
        type: Literal["s3"],
        url: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchSetStorageResponse:
        """Save or replace the S3 destination for batches in your organization.

        Context.dev
        writes `.context-dev-write-check` under the prefix before saving. Batches
        without an explicit `storage` use this default when prepared. Requires
        `batches:write`.

        Args:
          type: Destination service for batch result files.

          url: S3 bucket and optional prefix. Each gzipped NDJSON file is written under the
              batch ID, for example
              `s3://my-bucket/context-dev/batch_9f2c8a/part-0.ndjson.gz`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            "/batch/storage",
            body=maybe_transform(
                {
                    "type": type,
                    "url": url,
                },
                batch_set_storage_params.BatchSetStorageParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchSetStorageResponse,
        )

    def submit(
        self,
        *,
        input: batch_submit_params.Input,
        policies: SequenceNotStr[str] | Omit = omit,
        storage: StorageParam | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        webhook: batch_submit_params.Webhook | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchSubmitResponse:
        """
        Scrape up to 100,000 URLs or crawl a whole site in one request, with every
        Scrape Anything format. Get a webhook when it's done.

        Pass `storage` to send results to S3 for this batch only. It overrides the
        organization default set with `PUT /batch/storage`. If S3 refuses the test
        write, submission returns 400. Omit `storage` to use the default, if configured.

        Pass `webhook` to get notified, or track progress with `GET /batch/{batch_id}`.
        URLs and credits are checked after the batch is accepted, so a batch that fails
        those checks ends as `failed` with a `failure` code.

        Args:
          input: What to scrape: a list of URLs (`scrape`) or a site crawl (`crawl`).

          policies: IDs of access policies to apply to every page. A URL must pass all of them.
              Access policies must be enabled for your organization.

          storage: Amazon S3 destination for batch results. Allow the Context.dev delivery role to
              use `s3:PutObject` on the prefix only when `aws:PrincipalTag/organization_id`
              equals your Context.dev organization ID. Results remain available from
              `GET /batch/{batch_id}/results` even if an upload fails.

          tags: Tags to store on the batch. Filter `GET /batch/list` by them later.

          webhook: Webhook to notify when the batch finishes. Pass `retry: {}` for automatic
              retries, or omit `retry` for a single attempt.

          idempotency_key: Unique key for this submission. Retrying with the same key and body returns the
              original batch instead of a new one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/batch/submit",
            body=maybe_transform(
                {
                    "input": input,
                    "policies": policies,
                    "storage": storage,
                    "tags": tags,
                    "webhook": webhook,
                },
                batch_submit_params.BatchSubmitParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchSubmitResponse,
        )


class AsyncBatchResource(AsyncAPIResource):
    """Scrape up to 100,000 URLs or crawl a whole site in one request."""

    @cached_property
    def with_raw_response(self) -> AsyncBatchResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncBatchResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBatchResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return AsyncBatchResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        batch_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchRetrieveResponse:
        """
        Track a batch as it runs: pages done, credits used, and download links when it
        finishes. Results are kept for 180 days.

        Args:
          batch_id: ID of the batch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return await self._get(
            path_template("/batch/{batch_id}", batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchRetrieveResponse,
        )

    async def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        q: str | Omit = omit,
        search_type: Literal["exact", "prefix"] | Omit = omit,
        status: Literal["pending", "queued", "running", "cancelling", "completed", "cancelled", "failed"] | Omit = omit,
        tags: Union[str, SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchListResponse:
        """See every batch you've run, newest first.

        Filter by status or tag, or search by
        ID, start URL, or domain.

        Args:
          cursor: Cursor from the previous page's `next_cursor`. Omit for the first page.

          limit: Maximum number of batches to return per page.

          q: Text to search for in batch IDs, start URLs, sitemap domains, and tags.

          search_type: How `q` matches. `prefix` (default) matches the start of a term, for search as
              you type. `exact` matches whole terms.

          status: Filter by batch status.

          tags: Comma-separated tags. Returns batches that have any of them.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/batch/list",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "q": q,
                        "search_type": search_type,
                        "status": status,
                        "tags": tags,
                    },
                    batch_list_params.BatchListParams,
                ),
            ),
            cast_to=BatchListResponse,
        )

    async def delete(
        self,
        batch_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchDeleteResponse:
        """Permanently delete a finished batch and its results.

        Its webhook deliveries can
        no longer be retried.

        Args:
          batch_id: ID of the batch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return await self._delete(
            path_template("/batch/{batch_id}", batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchDeleteResponse,
        )

    async def cancel(
        self,
        batch_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchCancelResponse:
        """Stop a batch and get your unused credits back.

        Pages already in progress finish
        first.

        Args:
          batch_id: ID of the batch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return await self._post(
            path_template("/batch/{batch_id}/cancel", batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchCancelResponse,
        )

    async def clear_storage(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchClearStorageResponse:
        """Remove the organization default.

        Batches can still specify their own `storage`.
        This leaves files in S3 and destinations for already prepared batches unchanged.
        Requires `batches:write`.
        """
        return await self._delete(
            "/batch/storage",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchClearStorageResponse,
        )

    async def get_results(
        self,
        batch_id: str,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchGetResultsResponse:
        """
        Read a finished batch's results as JSON, page by page, in the same shape as
        `POST /web/scrape`. Results are kept for 180 days.

        Args:
          batch_id: ID of the batch.

          cursor: Cursor from the previous page's `next_cursor`. Omit for the first page.

          limit: Maximum number of results to return per page. Pages can hold fewer to stay under
              about 8 MB, so rely on `next_cursor`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return await self._get(
            path_template("/batch/{batch_id}/results", batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                    },
                    batch_get_results_params.BatchGetResultsParams,
                ),
            ),
            cast_to=BatchGetResultsResponse,
        )

    async def set_storage(
        self,
        *,
        type: Literal["s3"],
        url: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchSetStorageResponse:
        """Save or replace the S3 destination for batches in your organization.

        Context.dev
        writes `.context-dev-write-check` under the prefix before saving. Batches
        without an explicit `storage` use this default when prepared. Requires
        `batches:write`.

        Args:
          type: Destination service for batch result files.

          url: S3 bucket and optional prefix. Each gzipped NDJSON file is written under the
              batch ID, for example
              `s3://my-bucket/context-dev/batch_9f2c8a/part-0.ndjson.gz`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            "/batch/storage",
            body=await async_maybe_transform(
                {
                    "type": type,
                    "url": url,
                },
                batch_set_storage_params.BatchSetStorageParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchSetStorageResponse,
        )

    async def submit(
        self,
        *,
        input: batch_submit_params.Input,
        policies: SequenceNotStr[str] | Omit = omit,
        storage: StorageParam | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        webhook: batch_submit_params.Webhook | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchSubmitResponse:
        """
        Scrape up to 100,000 URLs or crawl a whole site in one request, with every
        Scrape Anything format. Get a webhook when it's done.

        Pass `storage` to send results to S3 for this batch only. It overrides the
        organization default set with `PUT /batch/storage`. If S3 refuses the test
        write, submission returns 400. Omit `storage` to use the default, if configured.

        Pass `webhook` to get notified, or track progress with `GET /batch/{batch_id}`.
        URLs and credits are checked after the batch is accepted, so a batch that fails
        those checks ends as `failed` with a `failure` code.

        Args:
          input: What to scrape: a list of URLs (`scrape`) or a site crawl (`crawl`).

          policies: IDs of access policies to apply to every page. A URL must pass all of them.
              Access policies must be enabled for your organization.

          storage: Amazon S3 destination for batch results. Allow the Context.dev delivery role to
              use `s3:PutObject` on the prefix only when `aws:PrincipalTag/organization_id`
              equals your Context.dev organization ID. Results remain available from
              `GET /batch/{batch_id}/results` even if an upload fails.

          tags: Tags to store on the batch. Filter `GET /batch/list` by them later.

          webhook: Webhook to notify when the batch finishes. Pass `retry: {}` for automatic
              retries, or omit `retry` for a single attempt.

          idempotency_key: Unique key for this submission. Retrying with the same key and body returns the
              original batch instead of a new one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/batch/submit",
            body=await async_maybe_transform(
                {
                    "input": input,
                    "policies": policies,
                    "storage": storage,
                    "tags": tags,
                    "webhook": webhook,
                },
                batch_submit_params.BatchSubmitParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchSubmitResponse,
        )


class BatchResourceWithRawResponse:
    def __init__(self, batch: BatchResource) -> None:
        self._batch = batch

        self.retrieve = to_raw_response_wrapper(
            batch.retrieve,
        )
        self.list = to_raw_response_wrapper(
            batch.list,
        )
        self.delete = to_raw_response_wrapper(
            batch.delete,
        )
        self.cancel = to_raw_response_wrapper(
            batch.cancel,
        )
        self.clear_storage = to_raw_response_wrapper(
            batch.clear_storage,
        )
        self.get_results = to_raw_response_wrapper(
            batch.get_results,
        )
        self.set_storage = to_raw_response_wrapper(
            batch.set_storage,
        )
        self.submit = to_raw_response_wrapper(
            batch.submit,
        )


class AsyncBatchResourceWithRawResponse:
    def __init__(self, batch: AsyncBatchResource) -> None:
        self._batch = batch

        self.retrieve = async_to_raw_response_wrapper(
            batch.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            batch.list,
        )
        self.delete = async_to_raw_response_wrapper(
            batch.delete,
        )
        self.cancel = async_to_raw_response_wrapper(
            batch.cancel,
        )
        self.clear_storage = async_to_raw_response_wrapper(
            batch.clear_storage,
        )
        self.get_results = async_to_raw_response_wrapper(
            batch.get_results,
        )
        self.set_storage = async_to_raw_response_wrapper(
            batch.set_storage,
        )
        self.submit = async_to_raw_response_wrapper(
            batch.submit,
        )


class BatchResourceWithStreamingResponse:
    def __init__(self, batch: BatchResource) -> None:
        self._batch = batch

        self.retrieve = to_streamed_response_wrapper(
            batch.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            batch.list,
        )
        self.delete = to_streamed_response_wrapper(
            batch.delete,
        )
        self.cancel = to_streamed_response_wrapper(
            batch.cancel,
        )
        self.clear_storage = to_streamed_response_wrapper(
            batch.clear_storage,
        )
        self.get_results = to_streamed_response_wrapper(
            batch.get_results,
        )
        self.set_storage = to_streamed_response_wrapper(
            batch.set_storage,
        )
        self.submit = to_streamed_response_wrapper(
            batch.submit,
        )


class AsyncBatchResourceWithStreamingResponse:
    def __init__(self, batch: AsyncBatchResource) -> None:
        self._batch = batch

        self.retrieve = async_to_streamed_response_wrapper(
            batch.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            batch.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            batch.delete,
        )
        self.cancel = async_to_streamed_response_wrapper(
            batch.cancel,
        )
        self.clear_storage = async_to_streamed_response_wrapper(
            batch.clear_storage,
        )
        self.get_results = async_to_streamed_response_wrapper(
            batch.get_results,
        )
        self.set_storage = async_to_streamed_response_wrapper(
            batch.set_storage,
        )
        self.submit = async_to_streamed_response_wrapper(
            batch.submit,
        )
