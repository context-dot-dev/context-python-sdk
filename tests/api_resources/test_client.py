# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from context.dev import ContextDev, AsyncContextDev
from tests.utils import assert_matches_type
from context.dev.types import SearchResponse
from context.dev._utils import parse_date

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestClient:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_search(self, client: ContextDev) -> None:
        client_ = client.search(
            query="attention is all you need",
        )
        assert_matches_type(SearchResponse, client_, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_search_with_all_params(self, client: ContextDev) -> None:
        client_ = client.search(
            query="attention is all you need",
            cursor="x",
            index={
                "id": "web",
                "date": {
                    "from": parse_date("2019-12-27"),
                    "to": parse_date("2019-12-27"),
                },
                "exclude_domains": ["reddit.com"],
                "highlights": {"max_characters": 100},
                "include_domains": ["xxx"],
                "languages": ["am"],
            },
            limit=1,
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            swarm={"id": "market-research"},
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1000,
                "behavior": "fail",
            },
            zdr="enabled",
        )
        assert_matches_type(SearchResponse, client_, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_search(self, client: ContextDev) -> None:
        response = client.with_raw_response.search(
            query="attention is all you need",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        client_ = response.parse()
        assert_matches_type(SearchResponse, client_, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_search(self, client: ContextDev) -> None:
        with client.with_streaming_response.search(
            query="attention is all you need",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            client_ = response.parse()
            assert_matches_type(SearchResponse, client_, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncClient:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_search(self, async_client: AsyncContextDev) -> None:
        client = await async_client.search(
            query="attention is all you need",
        )
        assert_matches_type(SearchResponse, client, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncContextDev) -> None:
        client = await async_client.search(
            query="attention is all you need",
            cursor="x",
            index={
                "id": "web",
                "date": {
                    "from": parse_date("2019-12-27"),
                    "to": parse_date("2019-12-27"),
                },
                "exclude_domains": ["reddit.com"],
                "highlights": {"max_characters": 100},
                "include_domains": ["xxx"],
                "languages": ["am"],
            },
            limit=1,
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            swarm={"id": "market-research"},
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1000,
                "behavior": "fail",
            },
            zdr="enabled",
        )
        assert_matches_type(SearchResponse, client, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_search(self, async_client: AsyncContextDev) -> None:
        response = await async_client.with_raw_response.search(
            query="attention is all you need",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        client = await response.parse()
        assert_matches_type(SearchResponse, client, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncContextDev) -> None:
        async with async_client.with_streaming_response.search(
            query="attention is all you need",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            client = await response.parse()
            assert_matches_type(SearchResponse, client, path=["response"])

        assert cast(Any, response.is_closed) is True
