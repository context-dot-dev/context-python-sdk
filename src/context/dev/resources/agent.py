# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import time
from typing import Dict, Union, Generator, AsyncGenerator
from typing_extensions import Literal, overload

import httpx

from ..types import (
    agent_list_params,
    agent_create_params,
    agent_events_params,
    agent_preview_params,
    agent_retrieve_params,
)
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
from .._streaming import Stream, AsyncStream
from .._exceptions import ContextDevError
from .._base_client import make_request_options
from ..types.agent_event import AgentEvent
from ..types.agent_list_response import AgentListResponse
from ..types.agent_cancel_response import AgentCancelResponse
from ..types.agent_create_response import AgentCreateResponse
from ..types.agent_events_response import AgentEventsResponse
from ..types.agent_preview_response import AgentPreviewResponse
from ..types.agent_retrieve_response import AgentRetrieveResponse

__all__ = ["AgentResource", "AsyncAgentResource"]


class AgentResource(SyncAPIResource):
    """Give an agent a task and collect an answer or a list as it researches the web."""

    def stream(self, run_id: str) -> Generator[AgentEvent, None, None]:
        """Follow activity through run.finished. Close the iterator to stop early."""
        last: str | Omit = omit
        failures = 0
        while True:
            before = last
            try:
                with self.events(run_id, stream=True, last_event_id=last, timeout=120) as events:
                    start = time.monotonic()
                    if events.response.status_code == 204:
                        return
                    for event in events:
                        last = event.id
                        yield event
                        if event.type == "run.finished":
                            return
                # A healthy idle window closes after 50 seconds.
                failures = 0 if last != before or time.monotonic() - start >= 30 else failures + 1
                if failures > 3:
                    raise ContextDevError("Agent stream repeatedly disconnected")
            except httpx.TransportError:
                failures = 1 if last != before else failures + 1
                if failures > 3:
                    raise
            self._sleep(0.25 * max(1, failures))

    @cached_property
    def with_raw_response(self) -> AgentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AgentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return AgentResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        task: str,
        effort: Literal["fast", "ultra", "max"] | Omit = omit,
        follow_up: agent_create_params.FollowUp | Omit = omit,
        inputs: SequenceNotStr[Union[str, Dict[str, Union[str, float, bool, None]]]] | Omit = omit,
        max_credits: int | Omit = omit,
        output: agent_create_params.Output | Omit = omit,
        policies: SequenceNotStr[str] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        webhook: agent_create_params.Webhook | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentCreateResponse:
        """Send a task for a report or list.

        Supply inputs to research known subjects or
        output.count to discover matches. Use follow_up.run_id to build on existing
        research in a new, separately billed run. Preview the plan with POST
        /agent/preview. Read results as they arrive, stream activity or receive a
        webhook. Check `usage.credits` for charges so far, which may include metered
        research on unresolved inputs.

        Args:
          task: What to find or answer, in plain language, up to 10,000 characters.

          effort: How much work goes into each result. Choose `fast` for speed and lower cost or
              `max` for deeper research.

          follow_up: Continue a finished run in this workspace. Ask a question, find more matches or
              enrich each prior result.

          inputs: Research each supplied name, URL or flat object independently, in order. Provide
              up to 100 subjects, 4 KiB each and 64 KiB total. Omit output.count.

          max_credits: Maximum credits for the run. Each verified result costs at least one credit. If
              this cap stops the run before it finishes, its status is `incomplete`.

          output: Choose an answer or list and define the fields of each result. Omit to infer
              from the task. A count or entity implies a list.

          policies: IDs of access policies to apply to every page the run reads. Access policies
              must be enabled for your organization.

          tags: Tags to store on the run. Filter `GET /agent` by them later.

          webhook: Where to send an event when the run ends. Omit `retry` for a single attempt.

          idempotency_key: Use a unique nonblank key for each run. To retry, send the same request with the
              same nonblank key you sent originally. Reusing the key with a different body
              returns `409`. If the original `Idempotency-Key` is missing, empty or
              whitespace-only, deduplication is disabled and a retry may create a second
              billable run.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/agent",
            body=maybe_transform(
                {
                    "task": task,
                    "effort": effort,
                    "follow_up": follow_up,
                    "inputs": inputs,
                    "max_credits": max_credits,
                    "output": output,
                    "policies": policies,
                    "tags": tags,
                    "webhook": webhook,
                },
                agent_create_params.AgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentCreateResponse,
        )

    def retrieve(
        self,
        run_id: str,
        *,
        cursor: str | Omit = omit,
        include_inputs: bool | Omit = omit,
        include_schema: bool | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentRetrieveResponse:
        """Retrieve a run with the results found so far.

        Poll with the last
        `output.next_cursor` to get only new list items. Results are kept for 180 days.

        Args:
          run_id: ID of the run.

          cursor: `next_cursor` from an earlier response, to get only the results after it. Omit
              to start from the first result.

          include_inputs: Include the original subjects to edit or repeat this run.

          include_schema: Include the original output schema for a structured run.

          limit: Maximum number of results to return.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not run_id:
            raise ValueError(f"Expected a non-empty value for `run_id` but received {run_id!r}")
        return self._get(
            path_template("/agent/{run_id}", run_id=run_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "include_inputs": include_inputs,
                        "include_schema": include_schema,
                        "limit": limit,
                    },
                    agent_retrieve_params.AgentRetrieveParams,
                ),
            ),
            cast_to=AgentRetrieveResponse,
        )

    def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        search: str | Omit = omit,
        status: Literal["queued", "running", "cancelling", "completed", "incomplete", "cancelled", "failed"]
        | Omit = omit,
        tags: Union[str, SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentListResponse:
        """List your runs, newest first.

        Filter by status or tags.

        Args:
          cursor: Cursor from the previous page's `next_cursor`. Omit for the first page.

          limit: Maximum number of runs to return per page.

          search: Case-insensitive text in the task or a tag. Each request checks up to 100 runs
              after other filters. Follow next_cursor even if a page is empty.

          status: Only return runs with this status.

          tags: Comma-separated tags. Returns runs that have any of them.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/agent",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "search": search,
                        "status": status,
                        "tags": tags,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            cast_to=AgentListResponse,
        )

    def cancel(
        self,
        run_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentCancelResponse:
        """Request that a run stop.

        Results and charges can still change while it is
        cancelling. Read `usage.credits` on the terminal run for the final charge,
        including metered work on unresolved inputs. A run that has already ended is
        returned unchanged.

        Args:
          run_id: ID of the run.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not run_id:
            raise ValueError(f"Expected a non-empty value for `run_id` but received {run_id!r}")
        return self._post(
            path_template("/agent/{run_id}/cancel", run_id=run_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentCancelResponse,
        )

    @overload
    def events(
        self,
        run_id: str,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        stream: Literal[False] | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentEventsResponse:
        """Poll for public research activity with next_cursor.

        Set stream=true or send
        Accept: text/event-stream for an ascending stream. Each SSE data field is one
        event. Reconnect with Last-Event-ID after 50 seconds or a disconnect. Stop at
        run.finished. Older runs only include their start and end.

        Args:
          run_id: ID of the run.

          cursor: Fetch activity after this event in the requested order.

          limit: Maximum events per page. A stream can send multiple pages.

          order: Use desc for newest first. Streams use asc.

          stream: Stream activity as server-sent events. Reconnect with Last-Event-ID.

          last_event_id: Resume a stream after the last event you processed. This header takes precedence
              over `cursor` when streaming.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def events(
        self,
        run_id: str,
        *,
        stream: Literal[True],
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream[AgentEvent]:
        """Poll for public research activity with next_cursor.

        Set stream=true or send
        Accept: text/event-stream for an ascending stream. Each SSE data field is one
        event. Reconnect with Last-Event-ID after 50 seconds or a disconnect. Stop at
        run.finished. Older runs only include their start and end.

        Args:
          run_id: ID of the run.

          stream: Stream activity as server-sent events. Reconnect with Last-Event-ID.

          cursor: Fetch activity after this event in the requested order.

          limit: Maximum events per page. A stream can send multiple pages.

          order: Use desc for newest first. Streams use asc.

          last_event_id: Resume a stream after the last event you processed. This header takes precedence
              over `cursor` when streaming.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def events(
        self,
        run_id: str,
        *,
        stream: bool,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentEventsResponse | Stream[AgentEvent]:
        """Poll for public research activity with next_cursor.

        Set stream=true or send
        Accept: text/event-stream for an ascending stream. Each SSE data field is one
        event. Reconnect with Last-Event-ID after 50 seconds or a disconnect. Stop at
        run.finished. Older runs only include their start and end.

        Args:
          run_id: ID of the run.

          stream: Stream activity as server-sent events. Reconnect with Last-Event-ID.

          cursor: Fetch activity after this event in the requested order.

          limit: Maximum events per page. A stream can send multiple pages.

          order: Use desc for newest first. Streams use asc.

          last_event_id: Resume a stream after the last event you processed. This header takes precedence
              over `cursor` when streaming.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    def events(
        self,
        run_id: str,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        stream: Literal[False] | Literal[True] | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentEventsResponse | Stream[AgentEvent]:
        if not run_id:
            raise ValueError(f"Expected a non-empty value for `run_id` but received {run_id!r}")
        extra_headers = {**strip_not_given({"Last-Event-ID": last_event_id}), **(extra_headers or {})}
        return self._get(
            path_template("/agent/{run_id}/events", run_id=run_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "order": order,
                        "stream": stream,
                    },
                    agent_events_params.AgentEventsParams,
                ),
            ),
            cast_to=AgentEventsResponse,
            stream=stream or False,
            stream_cls=Stream[AgentEvent],
        )

    def preview(
        self,
        *,
        task: str,
        effort: Literal["fast", "ultra", "max"] | Omit = omit,
        follow_up: agent_preview_params.FollowUp | Omit = omit,
        inputs: SequenceNotStr[Union[str, Dict[str, Union[str, float, bool, None]]]] | Omit = omit,
        max_credits: int | Omit = omit,
        output: agent_preview_params.Output | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentPreviewResponse:
        """
        Inspect the fields, planned results and credit ceiling without starting a run.
        Copy the output type, optional schema and non-null count or entity into output.
        Omit fields. For follow-ups, keep follow_up and omit entity and inputs.
        Previews, follow-ups and runs that need output or list size planning share 30
        requests per minute per organization.

        Args:
          task: What to find or answer, in plain language, up to 10,000 characters.

          effort: How much work goes into each result. Choose `fast` for speed and lower cost or
              `max` for deeper research.

          follow_up: Continue a finished run in this workspace. Ask a question, find more matches or
              enrich each prior result.

          inputs: Research each supplied name, URL or flat object independently, in order. Provide
              up to 100 subjects, 4 KiB each and 64 KiB total. Omit output.count.

          max_credits: Maximum credits for the run. Each verified result costs at least one credit. If
              this cap stops the run before it finishes, its status is `incomplete`.

          output: Choose an answer or list and define the fields of each result. Omit to infer
              from the task. A count or entity implies a list.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/agent/preview",
            body=maybe_transform(
                {
                    "task": task,
                    "effort": effort,
                    "follow_up": follow_up,
                    "inputs": inputs,
                    "max_credits": max_credits,
                    "output": output,
                },
                agent_preview_params.AgentPreviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentPreviewResponse,
        )


class AsyncAgentResource(AsyncAPIResource):
    """Give an agent a task and collect an answer or a list as it researches the web."""

    async def stream(self, run_id: str) -> AsyncGenerator[AgentEvent, None]:
        """Follow activity through run.finished. Close the iterator to stop early."""
        last: str | Omit = omit
        failures = 0
        while True:
            before = last
            try:
                async with await self.events(run_id, stream=True, last_event_id=last, timeout=120) as events:
                    start = time.monotonic()
                    if events.response.status_code == 204:
                        return
                    async for event in events:
                        last = event.id
                        yield event
                        if event.type == "run.finished":
                            return
                # A healthy idle window closes after 50 seconds.
                failures = 0 if last != before or time.monotonic() - start >= 30 else failures + 1
                if failures > 3:
                    raise ContextDevError("Agent stream repeatedly disconnected")
            except httpx.TransportError:
                failures = 1 if last != before else failures + 1
                if failures > 3:
                    raise
            await self._sleep(0.25 * max(1, failures))

    @cached_property
    def with_raw_response(self) -> AsyncAgentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return AsyncAgentResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        task: str,
        effort: Literal["fast", "ultra", "max"] | Omit = omit,
        follow_up: agent_create_params.FollowUp | Omit = omit,
        inputs: SequenceNotStr[Union[str, Dict[str, Union[str, float, bool, None]]]] | Omit = omit,
        max_credits: int | Omit = omit,
        output: agent_create_params.Output | Omit = omit,
        policies: SequenceNotStr[str] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        webhook: agent_create_params.Webhook | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentCreateResponse:
        """Send a task for a report or list.

        Supply inputs to research known subjects or
        output.count to discover matches. Use follow_up.run_id to build on existing
        research in a new, separately billed run. Preview the plan with POST
        /agent/preview. Read results as they arrive, stream activity or receive a
        webhook. Check `usage.credits` for charges so far, which may include metered
        research on unresolved inputs.

        Args:
          task: What to find or answer, in plain language, up to 10,000 characters.

          effort: How much work goes into each result. Choose `fast` for speed and lower cost or
              `max` for deeper research.

          follow_up: Continue a finished run in this workspace. Ask a question, find more matches or
              enrich each prior result.

          inputs: Research each supplied name, URL or flat object independently, in order. Provide
              up to 100 subjects, 4 KiB each and 64 KiB total. Omit output.count.

          max_credits: Maximum credits for the run. Each verified result costs at least one credit. If
              this cap stops the run before it finishes, its status is `incomplete`.

          output: Choose an answer or list and define the fields of each result. Omit to infer
              from the task. A count or entity implies a list.

          policies: IDs of access policies to apply to every page the run reads. Access policies
              must be enabled for your organization.

          tags: Tags to store on the run. Filter `GET /agent` by them later.

          webhook: Where to send an event when the run ends. Omit `retry` for a single attempt.

          idempotency_key: Use a unique nonblank key for each run. To retry, send the same request with the
              same nonblank key you sent originally. Reusing the key with a different body
              returns `409`. If the original `Idempotency-Key` is missing, empty or
              whitespace-only, deduplication is disabled and a retry may create a second
              billable run.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/agent",
            body=await async_maybe_transform(
                {
                    "task": task,
                    "effort": effort,
                    "follow_up": follow_up,
                    "inputs": inputs,
                    "max_credits": max_credits,
                    "output": output,
                    "policies": policies,
                    "tags": tags,
                    "webhook": webhook,
                },
                agent_create_params.AgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentCreateResponse,
        )

    async def retrieve(
        self,
        run_id: str,
        *,
        cursor: str | Omit = omit,
        include_inputs: bool | Omit = omit,
        include_schema: bool | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentRetrieveResponse:
        """Retrieve a run with the results found so far.

        Poll with the last
        `output.next_cursor` to get only new list items. Results are kept for 180 days.

        Args:
          run_id: ID of the run.

          cursor: `next_cursor` from an earlier response, to get only the results after it. Omit
              to start from the first result.

          include_inputs: Include the original subjects to edit or repeat this run.

          include_schema: Include the original output schema for a structured run.

          limit: Maximum number of results to return.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not run_id:
            raise ValueError(f"Expected a non-empty value for `run_id` but received {run_id!r}")
        return await self._get(
            path_template("/agent/{run_id}", run_id=run_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "include_inputs": include_inputs,
                        "include_schema": include_schema,
                        "limit": limit,
                    },
                    agent_retrieve_params.AgentRetrieveParams,
                ),
            ),
            cast_to=AgentRetrieveResponse,
        )

    async def list(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        search: str | Omit = omit,
        status: Literal["queued", "running", "cancelling", "completed", "incomplete", "cancelled", "failed"]
        | Omit = omit,
        tags: Union[str, SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentListResponse:
        """List your runs, newest first.

        Filter by status or tags.

        Args:
          cursor: Cursor from the previous page's `next_cursor`. Omit for the first page.

          limit: Maximum number of runs to return per page.

          search: Case-insensitive text in the task or a tag. Each request checks up to 100 runs
              after other filters. Follow next_cursor even if a page is empty.

          status: Only return runs with this status.

          tags: Comma-separated tags. Returns runs that have any of them.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/agent",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "search": search,
                        "status": status,
                        "tags": tags,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            cast_to=AgentListResponse,
        )

    async def cancel(
        self,
        run_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentCancelResponse:
        """Request that a run stop.

        Results and charges can still change while it is
        cancelling. Read `usage.credits` on the terminal run for the final charge,
        including metered work on unresolved inputs. A run that has already ended is
        returned unchanged.

        Args:
          run_id: ID of the run.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not run_id:
            raise ValueError(f"Expected a non-empty value for `run_id` but received {run_id!r}")
        return await self._post(
            path_template("/agent/{run_id}/cancel", run_id=run_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentCancelResponse,
        )

    @overload
    async def events(
        self,
        run_id: str,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        stream: Literal[False] | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentEventsResponse:
        """Poll for public research activity with next_cursor.

        Set stream=true or send
        Accept: text/event-stream for an ascending stream. Each SSE data field is one
        event. Reconnect with Last-Event-ID after 50 seconds or a disconnect. Stop at
        run.finished. Older runs only include their start and end.

        Args:
          run_id: ID of the run.

          cursor: Fetch activity after this event in the requested order.

          limit: Maximum events per page. A stream can send multiple pages.

          order: Use desc for newest first. Streams use asc.

          stream: Stream activity as server-sent events. Reconnect with Last-Event-ID.

          last_event_id: Resume a stream after the last event you processed. This header takes precedence
              over `cursor` when streaming.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def events(
        self,
        run_id: str,
        *,
        stream: Literal[True],
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncStream[AgentEvent]:
        """Poll for public research activity with next_cursor.

        Set stream=true or send
        Accept: text/event-stream for an ascending stream. Each SSE data field is one
        event. Reconnect with Last-Event-ID after 50 seconds or a disconnect. Stop at
        run.finished. Older runs only include their start and end.

        Args:
          run_id: ID of the run.

          stream: Stream activity as server-sent events. Reconnect with Last-Event-ID.

          cursor: Fetch activity after this event in the requested order.

          limit: Maximum events per page. A stream can send multiple pages.

          order: Use desc for newest first. Streams use asc.

          last_event_id: Resume a stream after the last event you processed. This header takes precedence
              over `cursor` when streaming.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def events(
        self,
        run_id: str,
        *,
        stream: bool,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentEventsResponse | AsyncStream[AgentEvent]:
        """Poll for public research activity with next_cursor.

        Set stream=true or send
        Accept: text/event-stream for an ascending stream. Each SSE data field is one
        event. Reconnect with Last-Event-ID after 50 seconds or a disconnect. Stop at
        run.finished. Older runs only include their start and end.

        Args:
          run_id: ID of the run.

          stream: Stream activity as server-sent events. Reconnect with Last-Event-ID.

          cursor: Fetch activity after this event in the requested order.

          limit: Maximum events per page. A stream can send multiple pages.

          order: Use desc for newest first. Streams use asc.

          last_event_id: Resume a stream after the last event you processed. This header takes precedence
              over `cursor` when streaming.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    async def events(
        self,
        run_id: str,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        stream: Literal[False] | Literal[True] | Omit = omit,
        last_event_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentEventsResponse | AsyncStream[AgentEvent]:
        if not run_id:
            raise ValueError(f"Expected a non-empty value for `run_id` but received {run_id!r}")
        extra_headers = {**strip_not_given({"Last-Event-ID": last_event_id}), **(extra_headers or {})}
        return await self._get(
            path_template("/agent/{run_id}/events", run_id=run_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "order": order,
                        "stream": stream,
                    },
                    agent_events_params.AgentEventsParams,
                ),
            ),
            cast_to=AgentEventsResponse,
            stream=stream or False,
            stream_cls=AsyncStream[AgentEvent],
        )

    async def preview(
        self,
        *,
        task: str,
        effort: Literal["fast", "ultra", "max"] | Omit = omit,
        follow_up: agent_preview_params.FollowUp | Omit = omit,
        inputs: SequenceNotStr[Union[str, Dict[str, Union[str, float, bool, None]]]] | Omit = omit,
        max_credits: int | Omit = omit,
        output: agent_preview_params.Output | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentPreviewResponse:
        """
        Inspect the fields, planned results and credit ceiling without starting a run.
        Copy the output type, optional schema and non-null count or entity into output.
        Omit fields. For follow-ups, keep follow_up and omit entity and inputs.
        Previews, follow-ups and runs that need output or list size planning share 30
        requests per minute per organization.

        Args:
          task: What to find or answer, in plain language, up to 10,000 characters.

          effort: How much work goes into each result. Choose `fast` for speed and lower cost or
              `max` for deeper research.

          follow_up: Continue a finished run in this workspace. Ask a question, find more matches or
              enrich each prior result.

          inputs: Research each supplied name, URL or flat object independently, in order. Provide
              up to 100 subjects, 4 KiB each and 64 KiB total. Omit output.count.

          max_credits: Maximum credits for the run. Each verified result costs at least one credit. If
              this cap stops the run before it finishes, its status is `incomplete`.

          output: Choose an answer or list and define the fields of each result. Omit to infer
              from the task. A count or entity implies a list.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/agent/preview",
            body=await async_maybe_transform(
                {
                    "task": task,
                    "effort": effort,
                    "follow_up": follow_up,
                    "inputs": inputs,
                    "max_credits": max_credits,
                    "output": output,
                },
                agent_preview_params.AgentPreviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentPreviewResponse,
        )


class AgentResourceWithRawResponse:
    def __init__(self, agent: AgentResource) -> None:
        self._agent = agent

        self.create = to_raw_response_wrapper(
            agent.create,
        )
        self.retrieve = to_raw_response_wrapper(
            agent.retrieve,
        )
        self.list = to_raw_response_wrapper(
            agent.list,
        )
        self.cancel = to_raw_response_wrapper(
            agent.cancel,
        )
        self.events = to_raw_response_wrapper(
            agent.events,
        )
        self.preview = to_raw_response_wrapper(
            agent.preview,
        )


class AsyncAgentResourceWithRawResponse:
    def __init__(self, agent: AsyncAgentResource) -> None:
        self._agent = agent

        self.create = async_to_raw_response_wrapper(
            agent.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            agent.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            agent.list,
        )
        self.cancel = async_to_raw_response_wrapper(
            agent.cancel,
        )
        self.events = async_to_raw_response_wrapper(
            agent.events,
        )
        self.preview = async_to_raw_response_wrapper(
            agent.preview,
        )


class AgentResourceWithStreamingResponse:
    def __init__(self, agent: AgentResource) -> None:
        self._agent = agent

        self.create = to_streamed_response_wrapper(
            agent.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            agent.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            agent.list,
        )
        self.cancel = to_streamed_response_wrapper(
            agent.cancel,
        )
        self.events = to_streamed_response_wrapper(
            agent.events,
        )
        self.preview = to_streamed_response_wrapper(
            agent.preview,
        )


class AsyncAgentResourceWithStreamingResponse:
    def __init__(self, agent: AsyncAgentResource) -> None:
        self._agent = agent

        self.create = async_to_streamed_response_wrapper(
            agent.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            agent.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            agent.list,
        )
        self.cancel = async_to_streamed_response_wrapper(
            agent.cancel,
        )
        self.events = async_to_streamed_response_wrapper(
            agent.events,
        )
        self.preview = async_to_streamed_response_wrapper(
            agent.preview,
        )
