# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from context.dev import ContextDev, AsyncContextDev
from tests.utils import assert_matches_type
from context.dev.types import (
    AgentListResponse,
    AgentCancelResponse,
    AgentCreateResponse,
    AgentEventsResponse,
    AgentPreviewResponse,
    AgentRetrieveResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAgent:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: ContextDev) -> None:
        agent = client.agent.create(
            task="Find Series A fintech startups founded in 2025.",
        )
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: ContextDev) -> None:
        agent = client.agent.create(
            task="Find Series A fintech startups founded in 2025.",
            effort="fast",
            follow_up={
                "run_id": "agent_210b9798eb53baa4e69d31c1071cf03d",
                "action": "answer",
            },
            inputs=["stripe.com", "linear.app"],
            max_credits=1,
            output={
                "count": 515,
                "entity": "x",
                "schema": {
                    "type": "bar",
                    "properties": "bar",
                    "required": "bar",
                },
                "type": "auto",
            },
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            tags=["leads"],
            webhook={
                "url": "https://example.com",
                "retry": {"delays_seconds": [10, 60, 300, 1800, 7200, 21600, 57600]},
            },
            idempotency_key="Idempotency-Key",
        )
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: ContextDev) -> None:
        response = client.agent.with_raw_response.create(
            task="Find Series A fintech startups founded in 2025.",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: ContextDev) -> None:
        with client.agent.with_streaming_response.create(
            task="Find Series A fintech startups founded in 2025.",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentCreateResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: ContextDev) -> None:
        agent = client.agent.retrieve(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )
        assert_matches_type(AgentRetrieveResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: ContextDev) -> None:
        agent = client.agent.retrieve(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            cursor="321",
            include_inputs=True,
            include_schema=True,
            limit=1,
        )
        assert_matches_type(AgentRetrieveResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: ContextDev) -> None:
        response = client.agent.with_raw_response.retrieve(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentRetrieveResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: ContextDev) -> None:
        with client.agent.with_streaming_response.retrieve(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentRetrieveResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: ContextDev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            client.agent.with_raw_response.retrieve(
                run_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: ContextDev) -> None:
        agent = client.agent.list()
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: ContextDev) -> None:
        agent = client.agent.list(
            cursor="agent_210b9798eb53baa4e69d31c1071cf03d",
            limit=1,
            search="x",
            status="queued",
            tags="leads,fintech",
        )
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: ContextDev) -> None:
        response = client.agent.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: ContextDev) -> None:
        with client.agent.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentListResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel(self, client: ContextDev) -> None:
        agent = client.agent.cancel(
            "agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )
        assert_matches_type(AgentCancelResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_cancel(self, client: ContextDev) -> None:
        response = client.agent.with_raw_response.cancel(
            "agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentCancelResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_cancel(self, client: ContextDev) -> None:
        with client.agent.with_streaming_response.cancel(
            "agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentCancelResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_cancel(self, client: ContextDev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            client.agent.with_raw_response.cancel(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_events_overload_1(self, client: ContextDev) -> None:
        agent = client.agent.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )
        assert_matches_type(AgentEventsResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_events_with_all_params_overload_1(self, client: ContextDev) -> None:
        agent = client.agent.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            cursor="2f60513c9993a67c3ca1a8c1071cf03d",
            limit=1,
            order="asc",
            stream=False,
            last_event_id="Last-Event-ID",
        )
        assert_matches_type(AgentEventsResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_events_overload_1(self, client: ContextDev) -> None:
        response = client.agent.with_raw_response.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentEventsResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_events_overload_1(self, client: ContextDev) -> None:
        with client.agent.with_streaming_response.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentEventsResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_events_overload_1(self, client: ContextDev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            client.agent.with_raw_response.events(
                run_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_events_overload_2(self, client: ContextDev) -> None:
        agent_stream = client.agent.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            stream=True,
        )
        agent_stream.response.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_events_with_all_params_overload_2(self, client: ContextDev) -> None:
        agent_stream = client.agent.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            stream=True,
            cursor="2f60513c9993a67c3ca1a8c1071cf03d",
            limit=1,
            order="asc",
            last_event_id="Last-Event-ID",
        )
        agent_stream.response.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_events_overload_2(self, client: ContextDev) -> None:
        response = client.agent.with_raw_response.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            stream=True,
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = response.parse()
        stream.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_events_overload_2(self, client: ContextDev) -> None:
        with client.agent.with_streaming_response.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            stream=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = response.parse()
            stream.close()

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_events_overload_2(self, client: ContextDev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            client.agent.with_raw_response.events(
                run_id="",
                stream=True,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_preview(self, client: ContextDev) -> None:
        agent = client.agent.preview(
            task="Find Series A fintech startups founded in 2025.",
        )
        assert_matches_type(AgentPreviewResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_preview_with_all_params(self, client: ContextDev) -> None:
        agent = client.agent.preview(
            task="Find Series A fintech startups founded in 2025.",
            effort="fast",
            follow_up={
                "run_id": "agent_210b9798eb53baa4e69d31c1071cf03d",
                "action": "answer",
            },
            inputs=["stripe.com", "linear.app"],
            max_credits=1,
            output={
                "count": 515,
                "entity": "x",
                "schema": {
                    "type": "bar",
                    "properties": "bar",
                    "required": "bar",
                },
                "type": "auto",
            },
        )
        assert_matches_type(AgentPreviewResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_preview(self, client: ContextDev) -> None:
        response = client.agent.with_raw_response.preview(
            task="Find Series A fintech startups founded in 2025.",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = response.parse()
        assert_matches_type(AgentPreviewResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_preview(self, client: ContextDev) -> None:
        with client.agent.with_streaming_response.preview(
            task="Find Series A fintech startups founded in 2025.",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = response.parse()
            assert_matches_type(AgentPreviewResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncAgent:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.create(
            task="Find Series A fintech startups founded in 2025.",
        )
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.create(
            task="Find Series A fintech startups founded in 2025.",
            effort="fast",
            follow_up={
                "run_id": "agent_210b9798eb53baa4e69d31c1071cf03d",
                "action": "answer",
            },
            inputs=["stripe.com", "linear.app"],
            max_credits=1,
            output={
                "count": 515,
                "entity": "x",
                "schema": {
                    "type": "bar",
                    "properties": "bar",
                    "required": "bar",
                },
                "type": "auto",
            },
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            tags=["leads"],
            webhook={
                "url": "https://example.com",
                "retry": {"delays_seconds": [10, 60, 300, 1800, 7200, 21600, 57600]},
            },
            idempotency_key="Idempotency-Key",
        )
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncContextDev) -> None:
        response = await async_client.agent.with_raw_response.create(
            task="Find Series A fintech startups founded in 2025.",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentCreateResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncContextDev) -> None:
        async with async_client.agent.with_streaming_response.create(
            task="Find Series A fintech startups founded in 2025.",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentCreateResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.retrieve(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )
        assert_matches_type(AgentRetrieveResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.retrieve(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            cursor="321",
            include_inputs=True,
            include_schema=True,
            limit=1,
        )
        assert_matches_type(AgentRetrieveResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncContextDev) -> None:
        response = await async_client.agent.with_raw_response.retrieve(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentRetrieveResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncContextDev) -> None:
        async with async_client.agent.with_streaming_response.retrieve(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentRetrieveResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncContextDev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            await async_client.agent.with_raw_response.retrieve(
                run_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.list()
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.list(
            cursor="agent_210b9798eb53baa4e69d31c1071cf03d",
            limit=1,
            search="x",
            status="queued",
            tags="leads,fintech",
        )
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncContextDev) -> None:
        response = await async_client.agent.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentListResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncContextDev) -> None:
        async with async_client.agent.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentListResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.cancel(
            "agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )
        assert_matches_type(AgentCancelResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_cancel(self, async_client: AsyncContextDev) -> None:
        response = await async_client.agent.with_raw_response.cancel(
            "agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentCancelResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_cancel(self, async_client: AsyncContextDev) -> None:
        async with async_client.agent.with_streaming_response.cancel(
            "agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentCancelResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_cancel(self, async_client: AsyncContextDev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            await async_client.agent.with_raw_response.cancel(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_events_overload_1(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )
        assert_matches_type(AgentEventsResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_events_with_all_params_overload_1(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            cursor="2f60513c9993a67c3ca1a8c1071cf03d",
            limit=1,
            order="asc",
            stream=False,
            last_event_id="Last-Event-ID",
        )
        assert_matches_type(AgentEventsResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_events_overload_1(self, async_client: AsyncContextDev) -> None:
        response = await async_client.agent.with_raw_response.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentEventsResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_events_overload_1(self, async_client: AsyncContextDev) -> None:
        async with async_client.agent.with_streaming_response.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentEventsResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_events_overload_1(self, async_client: AsyncContextDev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            await async_client.agent.with_raw_response.events(
                run_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_events_overload_2(self, async_client: AsyncContextDev) -> None:
        agent_stream = await async_client.agent.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            stream=True,
        )
        await agent_stream.response.aclose()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_events_with_all_params_overload_2(self, async_client: AsyncContextDev) -> None:
        agent_stream = await async_client.agent.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            stream=True,
            cursor="2f60513c9993a67c3ca1a8c1071cf03d",
            limit=1,
            order="asc",
            last_event_id="Last-Event-ID",
        )
        await agent_stream.response.aclose()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_events_overload_2(self, async_client: AsyncContextDev) -> None:
        response = await async_client.agent.with_raw_response.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            stream=True,
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = await response.parse()
        await stream.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_events_overload_2(self, async_client: AsyncContextDev) -> None:
        async with async_client.agent.with_streaming_response.events(
            run_id="agent_4c9a2e7b5d1f4a8e9c3b7d2f6a1e8c4b",
            stream=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = await response.parse()
            await stream.close()

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_events_overload_2(self, async_client: AsyncContextDev) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            await async_client.agent.with_raw_response.events(
                run_id="",
                stream=True,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_preview(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.preview(
            task="Find Series A fintech startups founded in 2025.",
        )
        assert_matches_type(AgentPreviewResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_preview_with_all_params(self, async_client: AsyncContextDev) -> None:
        agent = await async_client.agent.preview(
            task="Find Series A fintech startups founded in 2025.",
            effort="fast",
            follow_up={
                "run_id": "agent_210b9798eb53baa4e69d31c1071cf03d",
                "action": "answer",
            },
            inputs=["stripe.com", "linear.app"],
            max_credits=1,
            output={
                "count": 515,
                "entity": "x",
                "schema": {
                    "type": "bar",
                    "properties": "bar",
                    "required": "bar",
                },
                "type": "auto",
            },
        )
        assert_matches_type(AgentPreviewResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_preview(self, async_client: AsyncContextDev) -> None:
        response = await async_client.agent.with_raw_response.preview(
            task="Find Series A fintech startups founded in 2025.",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent = await response.parse()
        assert_matches_type(AgentPreviewResponse, agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_preview(self, async_client: AsyncContextDev) -> None:
        async with async_client.agent.with_streaming_response.preview(
            task="Find Series A fintech startups founded in 2025.",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent = await response.parse()
            assert_matches_type(AgentPreviewResponse, agent, path=["response"])

        assert cast(Any, response.is_closed) is True
