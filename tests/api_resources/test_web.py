# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from context.dev import ContextDev, AsyncContextDev
from tests.utils import assert_matches_type
from context.dev.types import (
    WebScrapeResponse,
    WebSearchResponse,
    WebAnswersResponse,
    WebMapURLsResponse,
    WebScreenshotResponse,
    WebWebCrawlMdResponse,
    WebExtractStyleguideResponse,
    WebExtractCompetitorsResponse,
)

# pyright: reportDeprecated=false

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestWeb:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_answers(self, client: ContextDev) -> None:
        web = client.web.answers(
            task="Find the pricing page URL and plan names for context.dev.",
        )
        assert_matches_type(WebAnswersResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_answers_with_all_params(self, client: ContextDev) -> None:
        web = client.web.answers(
            task="Find the pricing page URL and plan names for context.dev.",
            controls={
                "exclude_sources": ["string"],
                "sources": ["string"],
            },
            json_format={
                "pricing_page_url": "bar",
                "plans": "bar",
            },
            mode="fast",
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1000,
                "behavior": "fail",
            },
            zdr="enabled",
        )
        assert_matches_type(WebAnswersResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_answers(self, client: ContextDev) -> None:
        response = client.web.with_raw_response.answers(
            task="Find the pricing page URL and plan names for context.dev.",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = response.parse()
        assert_matches_type(WebAnswersResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_answers(self, client: ContextDev) -> None:
        with client.web.with_streaming_response.answers(
            task="Find the pricing page URL and plan names for context.dev.",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = response.parse()
            assert_matches_type(WebAnswersResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_extract_competitors(self, client: ContextDev) -> None:
        web = client.web.extract_competitors(
            domain="xxx",
        )
        assert_matches_type(WebExtractCompetitorsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_extract_competitors_with_all_params(self, client: ContextDev) -> None:
        web = client.web.extract_competitors(
            domain="xxx",
            num_competitors=1,
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1000,
                "behavior": "fail",
            },
            zdr="enabled",
        )
        assert_matches_type(WebExtractCompetitorsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_extract_competitors(self, client: ContextDev) -> None:
        response = client.web.with_raw_response.extract_competitors(
            domain="xxx",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = response.parse()
        assert_matches_type(WebExtractCompetitorsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_extract_competitors(self, client: ContextDev) -> None:
        with client.web.with_streaming_response.extract_competitors(
            domain="xxx",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = response.parse()
            assert_matches_type(WebExtractCompetitorsResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_extract_styleguide(self, client: ContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            web = client.web.extract_styleguide()

        assert_matches_type(WebExtractStyleguideResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_extract_styleguide_with_all_params(self, client: ContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            web = client.web.extract_styleguide(
                color_scheme="light",
                direct_url="https://example.com",
                domain="xxx",
                max_age_ms=0,
                policies=["string"],
                tags=["production", "team-alpha"],
                timeout_opts={
                    "milliseconds": 1,
                    "behavior": "fail",
                },
                zdr="enabled",
            )

        assert_matches_type(WebExtractStyleguideResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_extract_styleguide(self, client: ContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.web.with_raw_response.extract_styleguide()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = response.parse()
        assert_matches_type(WebExtractStyleguideResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_extract_styleguide(self, client: ContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            with client.web.with_streaming_response.extract_styleguide() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                web = response.parse()
                assert_matches_type(WebExtractStyleguideResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_map_urls(self, client: ContextDev) -> None:
        web = client.web.map_urls(
            domain="stripe.com",
        )
        assert_matches_type(WebMapURLsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_map_urls_with_all_params(self, client: ContextDev) -> None:
        web = client.web.map_urls(
            domain="stripe.com",
            custom_proxy={
                "host": "host",
                "port": 1,
                "password": "x",
                "username": "x",
            },
            exclude_url_regex="/tag/|/author/",
            headers={"foo": "J!"},
            include_subdomains=True,
            max_age_ms=0,
            max_links=1,
            policies=["string"],
            search="help center and troubleshooting articles",
            sitemap_url="https://example.com",
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1,
                "behavior": "fail",
            },
            url_regex="^https?://[^/]+/blog/",
            zdr="enabled",
        )
        assert_matches_type(WebMapURLsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_map_urls(self, client: ContextDev) -> None:
        response = client.web.with_raw_response.map_urls(
            domain="stripe.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = response.parse()
        assert_matches_type(WebMapURLsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_map_urls(self, client: ContextDev) -> None:
        with client.web.with_streaming_response.map_urls(
            domain="stripe.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = response.parse()
            assert_matches_type(WebMapURLsResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_scrape(self, client: ContextDev) -> None:
        web = client.web.scrape(
            url="https://example.com",
        )
        assert_matches_type(WebScrapeResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_scrape_with_all_params(self, client: ContextDev) -> None:
        web = client.web.scrape(
            url="https://example.com",
            allow_partial_formats=True,
            changes_params={
                "compare_by": ["content"],
                "diff": True,
                "stream_id": "x",
            },
            formats={
                "bytes": True,
                "changes": True,
                "highlights": True,
                "html": True,
                "images": True,
                "json": True,
                "markdown": True,
                "network": True,
                "parse": True,
                "product": True,
                "screenshot": True,
            },
            highlights_params={
                "query": "x",
                "max_characters": 100,
            },
            image_params={
                "dedupe": "none",
                "enrich": ["dimensions"],
            },
            json_params={
                "schema": {
                    "type": "bar",
                    "properties": "bar",
                    "required": "bar",
                    "additionalProperties": "bar",
                },
                "instructions": "instructions",
            },
            markdown_params={
                "include_images": True,
                "include_links": True,
                "inline_images": "placeholder",
                "source_preference": ["html-conversion"],
            },
            max_age_ms=0,
            network_params={"urls": ["https://*/api/events/*/prices*"]},
            parse_params={
                "rules": {
                    "title": "h1",
                    "links": {
                        "selector": "a",
                        "output": "@href",
                        "type": "list",
                    },
                },
                "type": "custom",
            },
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            product_params={
                "dedupe_images": True,
                "use_ai_fallback": True,
            },
            screenshot_params={
                "area": "viewport",
                "format": "png",
            },
            shared_params={
                "actions": [
                    {
                        "action": "Click the product details tab",
                        "type": "perform",
                    }
                ],
                "country": "US",
                "custom_proxy": {
                    "host": "host",
                    "port": 1,
                    "password": "x",
                    "username": "x",
                },
                "dismiss_cookies": True,
                "dismiss_popups": True,
                "exclude_selectors": ["P"],
                "headers": {"Accept-Language": "en-US"},
                "include_frames": "auto",
                "include_selectors": ["P"],
                "main_content_only": True,
                "parsers": {
                    "pdf": {
                        "end_page": 1,
                        "include_numbered_pages": True,
                        "ocr": "off",
                        "start_page": 1,
                    }
                },
                "profile": {
                    "profile_id": "prof_210b9798eb53baa4e69d31c1071cf03d",
                    "type": "existing",
                },
                "settle_animations": True,
                "theme": "light",
                "viewport": {
                    "height": 240,
                    "width": 240,
                },
                "wait_for": 500,
            },
            swarm={
                "id": "market-research",
                "once": True,
            },
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1,
                "behavior": "fail",
            },
            zdr="enabled",
        )
        assert_matches_type(WebScrapeResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_scrape(self, client: ContextDev) -> None:
        response = client.web.with_raw_response.scrape(
            url="https://example.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = response.parse()
        assert_matches_type(WebScrapeResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_scrape(self, client: ContextDev) -> None:
        with client.web.with_streaming_response.scrape(
            url="https://example.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = response.parse()
            assert_matches_type(WebScrapeResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_screenshot(self, client: ContextDev) -> None:
        web = client.web.screenshot()
        assert_matches_type(WebScreenshotResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_screenshot_with_all_params(self, client: ContextDev) -> None:
        web = client.web.screenshot(
            clear_popups=True,
            color_scheme="light",
            country="de",
            direct_url="https://example.com",
            domain="xxx",
            full_screenshot="true",
            handle_cookie_popup=True,
            headers={"foo": "J!"},
            max_age_ms=0,
            page="login",
            scroll_offset=0,
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1,
                "behavior": "fail",
            },
            viewport={
                "height": 240,
                "width": 240,
            },
            wait_for_ms=0,
            zdr="enabled",
        )
        assert_matches_type(WebScreenshotResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_screenshot(self, client: ContextDev) -> None:
        response = client.web.with_raw_response.screenshot()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = response.parse()
        assert_matches_type(WebScreenshotResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_screenshot(self, client: ContextDev) -> None:
        with client.web.with_streaming_response.screenshot() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = response.parse()
            assert_matches_type(WebScreenshotResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_search(self, client: ContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            web = client.web.search(
                query="Stripe API authentication",
            )

        assert_matches_type(WebSearchResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_search_with_all_params(self, client: ContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            web = client.web.search(
                query="Stripe API authentication",
                country="af",
                description_max_characters=0,
                exclude_domains=["xxx"],
                freshness="last_24_hours",
                highlights_options={
                    "enabled": True,
                    "max_characters": 100,
                },
                include_domains=["xxx"],
                languages="all",
                markdown_options={
                    "enabled": True,
                    "include_frames": "auto",
                    "include_images": True,
                    "include_links": True,
                    "max_age_ms": 0,
                    "pdf": {
                        "end": 1,
                        "should_parse": True,
                        "start": 1,
                    },
                    "shorten_base64_images": True,
                    "timeout_opts": {
                        "milliseconds": 1,
                        "behavior": "fail",
                    },
                    "use_main_content_only": True,
                    "wait_for_ms": 0,
                },
                num_results=10,
                policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
                tags=["production", "team-alpha"],
                timeout_opts={
                    "milliseconds": 1000,
                    "behavior": "fail",
                },
                zdr="enabled",
            )

        assert_matches_type(WebSearchResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_search(self, client: ContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.web.with_raw_response.search(
                query="Stripe API authentication",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = response.parse()
        assert_matches_type(WebSearchResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_search(self, client: ContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            with client.web.with_streaming_response.search(
                query="Stripe API authentication",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                web = response.parse()
                assert_matches_type(WebSearchResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_web_crawl_md(self, client: ContextDev) -> None:
        web = client.web.web_crawl_md(
            url="https://example.com",
        )
        assert_matches_type(WebWebCrawlMdResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_web_crawl_md_with_all_params(self, client: ContextDev) -> None:
        web = client.web.web_crawl_md(
            url="https://example.com",
            country="de",
            custom_proxy={
                "host": "host",
                "port": 1,
                "password": "x",
                "username": "x",
            },
            exclude_selectors=["x"],
            exclude_url_regex="/tag/|/author/",
            follow_subdomains=True,
            include_frames="auto",
            include_images=True,
            include_links=True,
            include_selectors=["x"],
            max_age_ms=0,
            max_depth=0,
            max_pages=10,
            pdf={
                "end": 1,
                "ocr": True,
                "should_parse": True,
                "start": 1,
            },
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            settle_animations=True,
            shorten_base64_images=True,
            source_preference=["html-conversion"],
            stop_after_ms=10000,
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1000,
                "behavior": "fail",
            },
            url_regex="^https?://[^/]+/blog/",
            use_main_content_only=True,
            wait_for_ms=0,
            zdr="enabled",
        )
        assert_matches_type(WebWebCrawlMdResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_web_crawl_md(self, client: ContextDev) -> None:
        response = client.web.with_raw_response.web_crawl_md(
            url="https://example.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = response.parse()
        assert_matches_type(WebWebCrawlMdResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_web_crawl_md(self, client: ContextDev) -> None:
        with client.web.with_streaming_response.web_crawl_md(
            url="https://example.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = response.parse()
            assert_matches_type(WebWebCrawlMdResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncWeb:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_answers(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.answers(
            task="Find the pricing page URL and plan names for context.dev.",
        )
        assert_matches_type(WebAnswersResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_answers_with_all_params(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.answers(
            task="Find the pricing page URL and plan names for context.dev.",
            controls={
                "exclude_sources": ["string"],
                "sources": ["string"],
            },
            json_format={
                "pricing_page_url": "bar",
                "plans": "bar",
            },
            mode="fast",
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1000,
                "behavior": "fail",
            },
            zdr="enabled",
        )
        assert_matches_type(WebAnswersResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_answers(self, async_client: AsyncContextDev) -> None:
        response = await async_client.web.with_raw_response.answers(
            task="Find the pricing page URL and plan names for context.dev.",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = await response.parse()
        assert_matches_type(WebAnswersResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_answers(self, async_client: AsyncContextDev) -> None:
        async with async_client.web.with_streaming_response.answers(
            task="Find the pricing page URL and plan names for context.dev.",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = await response.parse()
            assert_matches_type(WebAnswersResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_extract_competitors(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.extract_competitors(
            domain="xxx",
        )
        assert_matches_type(WebExtractCompetitorsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_extract_competitors_with_all_params(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.extract_competitors(
            domain="xxx",
            num_competitors=1,
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1000,
                "behavior": "fail",
            },
            zdr="enabled",
        )
        assert_matches_type(WebExtractCompetitorsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_extract_competitors(self, async_client: AsyncContextDev) -> None:
        response = await async_client.web.with_raw_response.extract_competitors(
            domain="xxx",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = await response.parse()
        assert_matches_type(WebExtractCompetitorsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_extract_competitors(self, async_client: AsyncContextDev) -> None:
        async with async_client.web.with_streaming_response.extract_competitors(
            domain="xxx",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = await response.parse()
            assert_matches_type(WebExtractCompetitorsResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_extract_styleguide(self, async_client: AsyncContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            web = await async_client.web.extract_styleguide()

        assert_matches_type(WebExtractStyleguideResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_extract_styleguide_with_all_params(self, async_client: AsyncContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            web = await async_client.web.extract_styleguide(
                color_scheme="light",
                direct_url="https://example.com",
                domain="xxx",
                max_age_ms=0,
                policies=["string"],
                tags=["production", "team-alpha"],
                timeout_opts={
                    "milliseconds": 1,
                    "behavior": "fail",
                },
                zdr="enabled",
            )

        assert_matches_type(WebExtractStyleguideResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_extract_styleguide(self, async_client: AsyncContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.web.with_raw_response.extract_styleguide()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = await response.parse()
        assert_matches_type(WebExtractStyleguideResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_extract_styleguide(self, async_client: AsyncContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.web.with_streaming_response.extract_styleguide() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                web = await response.parse()
                assert_matches_type(WebExtractStyleguideResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_map_urls(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.map_urls(
            domain="stripe.com",
        )
        assert_matches_type(WebMapURLsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_map_urls_with_all_params(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.map_urls(
            domain="stripe.com",
            custom_proxy={
                "host": "host",
                "port": 1,
                "password": "x",
                "username": "x",
            },
            exclude_url_regex="/tag/|/author/",
            headers={"foo": "J!"},
            include_subdomains=True,
            max_age_ms=0,
            max_links=1,
            policies=["string"],
            search="help center and troubleshooting articles",
            sitemap_url="https://example.com",
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1,
                "behavior": "fail",
            },
            url_regex="^https?://[^/]+/blog/",
            zdr="enabled",
        )
        assert_matches_type(WebMapURLsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_map_urls(self, async_client: AsyncContextDev) -> None:
        response = await async_client.web.with_raw_response.map_urls(
            domain="stripe.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = await response.parse()
        assert_matches_type(WebMapURLsResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_map_urls(self, async_client: AsyncContextDev) -> None:
        async with async_client.web.with_streaming_response.map_urls(
            domain="stripe.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = await response.parse()
            assert_matches_type(WebMapURLsResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_scrape(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.scrape(
            url="https://example.com",
        )
        assert_matches_type(WebScrapeResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_scrape_with_all_params(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.scrape(
            url="https://example.com",
            allow_partial_formats=True,
            changes_params={
                "compare_by": ["content"],
                "diff": True,
                "stream_id": "x",
            },
            formats={
                "bytes": True,
                "changes": True,
                "highlights": True,
                "html": True,
                "images": True,
                "json": True,
                "markdown": True,
                "network": True,
                "parse": True,
                "product": True,
                "screenshot": True,
            },
            highlights_params={
                "query": "x",
                "max_characters": 100,
            },
            image_params={
                "dedupe": "none",
                "enrich": ["dimensions"],
            },
            json_params={
                "schema": {
                    "type": "bar",
                    "properties": "bar",
                    "required": "bar",
                    "additionalProperties": "bar",
                },
                "instructions": "instructions",
            },
            markdown_params={
                "include_images": True,
                "include_links": True,
                "inline_images": "placeholder",
                "source_preference": ["html-conversion"],
            },
            max_age_ms=0,
            network_params={"urls": ["https://*/api/events/*/prices*"]},
            parse_params={
                "rules": {
                    "title": "h1",
                    "links": {
                        "selector": "a",
                        "output": "@href",
                        "type": "list",
                    },
                },
                "type": "custom",
            },
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            product_params={
                "dedupe_images": True,
                "use_ai_fallback": True,
            },
            screenshot_params={
                "area": "viewport",
                "format": "png",
            },
            shared_params={
                "actions": [
                    {
                        "action": "Click the product details tab",
                        "type": "perform",
                    }
                ],
                "country": "US",
                "custom_proxy": {
                    "host": "host",
                    "port": 1,
                    "password": "x",
                    "username": "x",
                },
                "dismiss_cookies": True,
                "dismiss_popups": True,
                "exclude_selectors": ["P"],
                "headers": {"Accept-Language": "en-US"},
                "include_frames": "auto",
                "include_selectors": ["P"],
                "main_content_only": True,
                "parsers": {
                    "pdf": {
                        "end_page": 1,
                        "include_numbered_pages": True,
                        "ocr": "off",
                        "start_page": 1,
                    }
                },
                "profile": {
                    "profile_id": "prof_210b9798eb53baa4e69d31c1071cf03d",
                    "type": "existing",
                },
                "settle_animations": True,
                "theme": "light",
                "viewport": {
                    "height": 240,
                    "width": 240,
                },
                "wait_for": 500,
            },
            swarm={
                "id": "market-research",
                "once": True,
            },
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1,
                "behavior": "fail",
            },
            zdr="enabled",
        )
        assert_matches_type(WebScrapeResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_scrape(self, async_client: AsyncContextDev) -> None:
        response = await async_client.web.with_raw_response.scrape(
            url="https://example.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = await response.parse()
        assert_matches_type(WebScrapeResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_scrape(self, async_client: AsyncContextDev) -> None:
        async with async_client.web.with_streaming_response.scrape(
            url="https://example.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = await response.parse()
            assert_matches_type(WebScrapeResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_screenshot(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.screenshot()
        assert_matches_type(WebScreenshotResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_screenshot_with_all_params(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.screenshot(
            clear_popups=True,
            color_scheme="light",
            country="de",
            direct_url="https://example.com",
            domain="xxx",
            full_screenshot="true",
            handle_cookie_popup=True,
            headers={"foo": "J!"},
            max_age_ms=0,
            page="login",
            scroll_offset=0,
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1,
                "behavior": "fail",
            },
            viewport={
                "height": 240,
                "width": 240,
            },
            wait_for_ms=0,
            zdr="enabled",
        )
        assert_matches_type(WebScreenshotResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_screenshot(self, async_client: AsyncContextDev) -> None:
        response = await async_client.web.with_raw_response.screenshot()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = await response.parse()
        assert_matches_type(WebScreenshotResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_screenshot(self, async_client: AsyncContextDev) -> None:
        async with async_client.web.with_streaming_response.screenshot() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = await response.parse()
            assert_matches_type(WebScreenshotResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_search(self, async_client: AsyncContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            web = await async_client.web.search(
                query="Stripe API authentication",
            )

        assert_matches_type(WebSearchResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            web = await async_client.web.search(
                query="Stripe API authentication",
                country="af",
                description_max_characters=0,
                exclude_domains=["xxx"],
                freshness="last_24_hours",
                highlights_options={
                    "enabled": True,
                    "max_characters": 100,
                },
                include_domains=["xxx"],
                languages="all",
                markdown_options={
                    "enabled": True,
                    "include_frames": "auto",
                    "include_images": True,
                    "include_links": True,
                    "max_age_ms": 0,
                    "pdf": {
                        "end": 1,
                        "should_parse": True,
                        "start": 1,
                    },
                    "shorten_base64_images": True,
                    "timeout_opts": {
                        "milliseconds": 1,
                        "behavior": "fail",
                    },
                    "use_main_content_only": True,
                    "wait_for_ms": 0,
                },
                num_results=10,
                policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
                tags=["production", "team-alpha"],
                timeout_opts={
                    "milliseconds": 1000,
                    "behavior": "fail",
                },
                zdr="enabled",
            )

        assert_matches_type(WebSearchResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_search(self, async_client: AsyncContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.web.with_raw_response.search(
                query="Stripe API authentication",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = await response.parse()
        assert_matches_type(WebSearchResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncContextDev) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.web.with_streaming_response.search(
                query="Stripe API authentication",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                web = await response.parse()
                assert_matches_type(WebSearchResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_web_crawl_md(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.web_crawl_md(
            url="https://example.com",
        )
        assert_matches_type(WebWebCrawlMdResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_web_crawl_md_with_all_params(self, async_client: AsyncContextDev) -> None:
        web = await async_client.web.web_crawl_md(
            url="https://example.com",
            country="de",
            custom_proxy={
                "host": "host",
                "port": 1,
                "password": "x",
                "username": "x",
            },
            exclude_selectors=["x"],
            exclude_url_regex="/tag/|/author/",
            follow_subdomains=True,
            include_frames="auto",
            include_images=True,
            include_links=True,
            include_selectors=["x"],
            max_age_ms=0,
            max_depth=0,
            max_pages=10,
            pdf={
                "end": 1,
                "ocr": True,
                "should_parse": True,
                "start": 1,
            },
            policies=["pol_3f9c2a7e5b8d4c1f9a6e0b2d7c4f8a1e"],
            settle_animations=True,
            shorten_base64_images=True,
            source_preference=["html-conversion"],
            stop_after_ms=10000,
            tags=["production", "team-alpha"],
            timeout_opts={
                "milliseconds": 1000,
                "behavior": "fail",
            },
            url_regex="^https?://[^/]+/blog/",
            use_main_content_only=True,
            wait_for_ms=0,
            zdr="enabled",
        )
        assert_matches_type(WebWebCrawlMdResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_web_crawl_md(self, async_client: AsyncContextDev) -> None:
        response = await async_client.web.with_raw_response.web_crawl_md(
            url="https://example.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        web = await response.parse()
        assert_matches_type(WebWebCrawlMdResponse, web, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_web_crawl_md(self, async_client: AsyncContextDev) -> None:
        async with async_client.web.with_streaming_response.web_crawl_md(
            url="https://example.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            web = await response.parse()
            assert_matches_type(WebWebCrawlMdResponse, web, path=["response"])

        assert cast(Any, response.is_closed) is True
