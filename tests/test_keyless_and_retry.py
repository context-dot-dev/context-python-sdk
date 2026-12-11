from __future__ import annotations

import os
import json
from typing import Iterator, AsyncIterator
from unittest import mock
from typing_extensions import override

import httpx
import pytest
from respx import MockRouter

from context.dev import ContextDev, RateLimitError, APITimeoutError, AsyncContextDev
from context.dev._models import FinalRequestOptions

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


def _low_retry_timeout(*_args: object, **_kwargs: object) -> float:
    return 0.01


class _TrackingSyncStream(httpx.SyncByteStream):
    def __init__(self, payload: bytes, *, fail_with: Exception | None = None) -> None:
        self._payload = payload
        self._fail_with = fail_with
        self.closed = False

    @override
    def __iter__(self) -> Iterator[bytes]:
        if self._fail_with is not None:
            raise self._fail_with
        yield self._payload

    @override
    def close(self) -> None:
        self.closed = True


class _TrackingAsyncStream(httpx.AsyncByteStream):
    def __init__(self, payload: bytes, *, fail_with: Exception | None = None) -> None:
        self._payload = payload
        self._fail_with = fail_with
        self.closed = False

    @override
    async def __aiter__(self) -> AsyncIterator[bytes]:
        if self._fail_with is not None:
            raise self._fail_with
        yield self._payload

    @override
    async def aclose(self) -> None:
        self.closed = True


class TestKeylessAuthIsolation:
    def test_empty_api_key_runs_keyless_even_with_env_var_and_custom_headers(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setenv("CONTEXT_DEV_API_KEY", "ctxt_env_secret")
        monkeypatch.setenv("CONTEXT_DEV_CUSTOM_HEADERS", "AuThOrIzAtIoN: Bearer leaked\nX-Trace-Id: keep-me")

        seen_headers: list[httpx.Headers] = []

        def handler(request: httpx.Request) -> httpx.Response:
            seen_headers.append(request.headers)
            return httpx.Response(200, json={"markdown": {"data": "ok"}})

        http_client = httpx.Client(transport=httpx.MockTransport(handler))
        client = ContextDev(base_url=base_url, api_key="", http_client=http_client)
        try:
            assert client.api_key is None
            client.web.scrape(url="https://example.com")
            assert len(seen_headers) == 1
            assert "authorization" not in seen_headers[0]
            assert seen_headers[0].get("x-trace-id") == "keep-me"

            # Explicit per-request override is still honored.
            client.web.scrape(
                url="https://example.com",
                extra_headers={"Authorization": "Bearer explicit_override"},
            )
            assert seen_headers[1].get("authorization") == "Bearer explicit_override"
        finally:
            client.close()

    def test_whitespace_api_key_runs_keyless(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("CONTEXT_DEV_API_KEY", "ctxt_env_secret")
        monkeypatch.setenv("CONTEXT_DEV_CUSTOM_HEADERS", "Authorization: Bearer leaked")

        client = ContextDev(base_url=base_url, api_key="   ")
        try:
            assert client.api_key is None
            req = client._build_request(FinalRequestOptions(method="post", url="/web/scrape"))
            assert "authorization" not in req.headers
        finally:
            client.close()

    def test_empty_env_api_key_omits_authorization_header(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("CONTEXT_DEV_API_KEY", "")

        client = ContextDev(base_url=base_url)
        try:
            assert client.api_key is None
            req = client._build_request(FinalRequestOptions(method="post", url="/web/scrape"))
            assert "authorization" not in req.headers
        finally:
            client.close()

    def test_none_api_key_preserves_env_var_fallback(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("CONTEXT_DEV_API_KEY", "ctxt_env_secret")

        client = ContextDev(base_url=base_url, api_key=None)
        try:
            assert client.api_key == "ctxt_env_secret"
            req = client._build_request(FinalRequestOptions(method="post", url="/web/scrape"))
            assert req.headers.get("Authorization") == "Bearer ctxt_env_secret"
        finally:
            client.close()

    def test_copy_preserves_none_as_keep_and_empty_clears_key_and_auth_header(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setenv("CONTEXT_DEV_API_KEY", "ctxt_env_secret")
        monkeypatch.setenv("CONTEXT_DEV_CUSTOM_HEADERS", "Authorization: Bearer env_leaked")

        keyless = ContextDev(base_url=base_url, api_key="")
        copied_keyless = keyless.copy(max_retries=1)
        authed = ContextDev(
            base_url=base_url,
            api_key="ctxt_explicit",
            default_headers={"AuThOrIzAtIoN": "Bearer inherited", "X-Keep": "1"},
        )
        kept_with_none = authed.copy(api_key=None)
        cleared_empty = authed.with_options(api_key="")
        cleared_whitespace = authed.with_options(api_key="  ")
        try:
            assert copied_keyless.api_key is None
            assert "authorization" not in copied_keyless._build_request(
                FinalRequestOptions(method="post", url="/web/scrape")
            ).headers

            # Backwards compatibility: `copy(api_key=None)` keeps the existing key.
            assert kept_with_none.api_key == "ctxt_explicit"

            for cleared in (cleared_empty, cleared_whitespace):
                assert cleared.api_key is None
                req = cleared._build_request(FinalRequestOptions(method="post", url="/web/scrape"))
                assert "authorization" not in req.headers
                assert req.headers.get("x-keep") == "1"
        finally:
            keyless.close()
            authed.close()

    async def test_async_keyless_isolation_and_copy(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("CONTEXT_DEV_API_KEY", "ctxt_env_secret")
        monkeypatch.setenv("CONTEXT_DEV_CUSTOM_HEADERS", "AuThOrIzAtIoN: Bearer leaked\nX-Trace: ok")

        seen_headers: list[httpx.Headers] = []

        async def handler(request: httpx.Request) -> httpx.Response:
            seen_headers.append(request.headers)
            return httpx.Response(200, json={"markdown": {"data": "ok"}})

        http_client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
        keyless = AsyncContextDev(base_url=base_url, api_key="", http_client=http_client)
        copied_keyless = keyless.copy(max_retries=1)
        authed = AsyncContextDev(
            base_url=base_url,
            api_key="ctxt_explicit",
            default_headers={"Authorization": "Bearer inherited"},
            http_client=http_client,
        )
        kept = authed.copy(api_key=None)
        cleared = authed.with_options(api_key="")
        try:
            assert keyless.api_key is None
            assert copied_keyless.api_key is None
            assert kept.api_key == "ctxt_explicit"
            assert cleared.api_key is None

            await keyless.web.scrape(url="https://example.com")
            await copied_keyless.web.scrape(url="https://example.com")
            await cleared.web.scrape(url="https://example.com")
            await keyless.web.scrape(
                url="https://example.com",
                extra_headers={"Authorization": "Bearer per_req"},
            )
            assert "authorization" not in seen_headers[0]
            assert seen_headers[0].get("x-trace") == "ok"
            assert "authorization" not in seen_headers[1]
            assert "authorization" not in seen_headers[2]
            assert seen_headers[3].get("authorization") == "Bearer per_req"
        finally:
            await keyless.close()
            await authed.close()


class TestRateLimitRetryHandling:
    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    @pytest.mark.respx(base_url=base_url)
    def test_keyless_limit_reached_429_does_not_retry(self, respx_mock: MockRouter) -> None:
        route = respx_mock.post("/web/scrape").mock(
            return_value=httpx.Response(
                429,
                json={"error_code": "KEYLESS_LIMIT_REACHED", "message": "Daily keyless quota reached."},
            )
        )
        client = ContextDev(base_url=base_url, api_key="", max_retries=3)
        try:
            with pytest.raises(RateLimitError):
                client.web.scrape(url="https://example.com")
            assert route.call_count == 1
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    def test_unread_streamed_keyless_429_and_unrecognized_header_do_not_retry_and_close_stream(self) -> None:
        streams: list[_TrackingSyncStream] = []

        def handler(_request: httpx.Request) -> httpx.Response:
            stream = _TrackingSyncStream(
                json.dumps({"error_code": "KEYLESS_LIMIT_REACHED", "message": "Quota reached."}).encode("utf-8")
            )
            streams.append(stream)
            return httpx.Response(
                429,
                headers={"content-type": "application/json", "x-should-retry": "other"},
                stream=stream,
            )

        http_client = httpx.Client(transport=httpx.MockTransport(handler))
        client = ContextDev(base_url=base_url, api_key="", max_retries=3, http_client=http_client)
        try:
            with pytest.raises(RateLimitError):
                with client.web.with_streaming_response.scrape(url="https://example.com"):
                    pass
            assert len(streams) == 1
            assert streams[0].closed is True
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    def test_streamed_429_read_timeout_closes_stream_and_retries_via_sdk(self) -> None:
        streams: list[_TrackingSyncStream] = []

        def handler(_request: httpx.Request) -> httpx.Response:
            if len(streams) == 0:
                stream = _TrackingSyncStream(b"", fail_with=httpx.ReadTimeout("timed out reading body"))
                streams.append(stream)
                return httpx.Response(429, headers={"content-type": "application/json"}, stream=stream)
            stream = _TrackingSyncStream(json.dumps({"markdown": {"data": "recovered"}}).encode("utf-8"))
            streams.append(stream)
            return httpx.Response(200, headers={"content-type": "application/json"}, stream=stream)

        http_client = httpx.Client(transport=httpx.MockTransport(handler))
        client = ContextDev(base_url=base_url, api_key="ctxt_test", max_retries=2, http_client=http_client)
        try:
            with client.web.with_streaming_response.scrape(url="https://example.com") as resp:
                page = resp.parse()
                assert page.markdown is not None
                assert page.markdown.data == "recovered"
            assert len(streams) == 2
            assert streams[0].closed is True
            assert streams[1].closed is True
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    def test_streamed_429_persistent_read_timeout_translates_to_api_timeout_error(self) -> None:
        streams: list[_TrackingSyncStream] = []

        def handler(_request: httpx.Request) -> httpx.Response:
            stream = _TrackingSyncStream(b"", fail_with=httpx.ReadTimeout("timed out reading body"))
            streams.append(stream)
            return httpx.Response(429, headers={"content-type": "application/json"}, stream=stream)

        http_client = httpx.Client(transport=httpx.MockTransport(handler))
        client = ContextDev(base_url=base_url, api_key="ctxt_test", max_retries=1, http_client=http_client)
        try:
            with pytest.raises(APITimeoutError):
                with client.web.with_streaming_response.scrape(url="https://example.com"):
                    pass
            assert len(streams) == 2
            assert all(s.closed for s in streams)
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    def test_streamed_429_terminal_header_honored_even_if_body_read_fails(self) -> None:
        streams: list[_TrackingSyncStream] = []

        def handler(_request: httpx.Request) -> httpx.Response:
            stream = _TrackingSyncStream(b"", fail_with=httpx.ReadTimeout("timed out reading body"))
            streams.append(stream)
            return httpx.Response(
                429,
                headers={"Retry-After": "3600", "content-type": "application/json"},
                stream=stream,
            )

        http_client = httpx.Client(transport=httpx.MockTransport(handler))
        client = ContextDev(base_url=base_url, api_key="ctxt_test", max_retries=3, http_client=http_client)
        try:
            with pytest.raises(RateLimitError):
                with client.web.with_streaming_response.scrape(url="https://example.com"):
                    pass
            assert len(streams) == 1
            assert streams[0].closed is True
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    @pytest.mark.respx(base_url=base_url)
    def test_long_retry_after_429_does_not_retry(self, respx_mock: MockRouter) -> None:
        route = respx_mock.post("/web/scrape").mock(
            return_value=httpx.Response(
                429,
                headers={"Retry-After": "3600"},
                json={"error_code": "RATE_LIMIT_EXCEEDED", "message": "Try again in an hour."},
            )
        )
        client = ContextDev(base_url=base_url, api_key="ctxt_test", max_retries=3)
        try:
            with pytest.raises(RateLimitError):
                client.web.scrape(url="https://example.com")
            assert route.call_count == 1
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    @pytest.mark.respx(base_url=base_url)
    def test_short_retry_after_429_still_retries(self, respx_mock: MockRouter) -> None:
        route = respx_mock.post("/web/scrape").mock(
            side_effect=[
                httpx.Response(
                    429,
                    headers={"Retry-After": "5"},
                    json={"error_code": "CONCURRENCY_LIMIT", "retry_condition": "available_concurrency"},
                ),
                httpx.Response(200, json={"markdown": {"data": "# ok"}}),
            ]
        )
        client = ContextDev(base_url=base_url, api_key="ctxt_test", max_retries=2)
        try:
            page = client.web.scrape(url="https://example.com")
            assert route.call_count == 2
            assert page.markdown is not None
            assert page.markdown.data == "# ok"
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    @pytest.mark.respx(base_url=base_url)
    def test_x_should_retry_true_overrides_keyless_and_long_retry_after(self, respx_mock: MockRouter) -> None:
        route = respx_mock.post("/web/scrape").mock(
            side_effect=[
                httpx.Response(
                    429,
                    headers={"Retry-After": "3600", "x-should-retry": "true"},
                    json={"error_code": "KEYLESS_LIMIT_REACHED"},
                ),
                httpx.Response(200, json={"markdown": {"data": "recovered"}}),
            ]
        )
        client = ContextDev(base_url=base_url, api_key="", max_retries=2)
        try:
            page = client.web.scrape(url="https://example.com")
            assert route.call_count == 2
            assert page.markdown is not None
            assert page.markdown.data == "recovered"
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    @pytest.mark.respx(base_url=base_url)
    def test_deeply_nested_json_429_does_not_raise_recursion_error_and_retries(self, respx_mock: MockRouter) -> None:
        deeply_nested = ("[" * 2000) + ("]" * 2000)
        route = respx_mock.post("/web/scrape").mock(
            side_effect=[
                httpx.Response(429, headers={"content-type": "application/json"}, content=deeply_nested.encode("utf-8")),
                httpx.Response(200, json={"markdown": {"data": "recovered"}}),
            ]
        )
        client = ContextDev(base_url=base_url, api_key="ctxt_test", max_retries=2)
        try:
            page = client.web.scrape(url="https://example.com")
            assert route.call_count == 2
            assert page.markdown is not None
            assert page.markdown.data == "recovered"
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    @pytest.mark.respx(base_url=base_url)
    def test_x_should_retry_false_overrides_short_retry_after(self, respx_mock: MockRouter) -> None:
        route = respx_mock.post("/web/scrape").mock(
            return_value=httpx.Response(
                429,
                headers={"Retry-After": "2", "x-should-retry": "false"},
                json={"error_code": "CONCURRENCY_LIMIT"},
            )
        )
        client = ContextDev(base_url=base_url, api_key="ctxt_test", max_retries=3)
        try:
            with pytest.raises(RateLimitError):
                client.web.scrape(url="https://example.com")
            assert route.call_count == 1
        finally:
            client.close()

    @mock.patch("context.dev._base_client.BaseClient._calculate_retry_timeout", _low_retry_timeout)
    async def test_async_unread_streamed_keyless_429_and_read_failure_handling(self) -> None:
        keyless_streams: list[_TrackingAsyncStream] = []

        async def keyless_handler(_request: httpx.Request) -> httpx.Response:
            stream = _TrackingAsyncStream(
                json.dumps({"error_code": "KEYLESS_LIMIT_REACHED"}).encode("utf-8")
            )
            keyless_streams.append(stream)
            return httpx.Response(
                429,
                headers={"content-type": "application/json", "x-should-retry": "other"},
                stream=stream,
            )

        client1 = AsyncContextDev(
            base_url=base_url,
            api_key="",
            max_retries=3,
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(keyless_handler)),
        )
        try:
            with pytest.raises(RateLimitError):
                async with client1.web.with_streaming_response.scrape(url="https://example.com"):
                    pass
            assert len(keyless_streams) == 1
            assert keyless_streams[0].closed is True
        finally:
            await client1.close()

        timeout_streams: list[_TrackingAsyncStream] = []

        async def timeout_handler(_request: httpx.Request) -> httpx.Response:
            if len(timeout_streams) == 0:
                stream = _TrackingAsyncStream(b"", fail_with=httpx.ReadTimeout("async read timeout"))
                timeout_streams.append(stream)
                return httpx.Response(429, headers={"content-type": "application/json"}, stream=stream)
            stream = _TrackingAsyncStream(json.dumps({"markdown": {"data": "async ok"}}).encode("utf-8"))
            timeout_streams.append(stream)
            return httpx.Response(200, headers={"content-type": "application/json"}, stream=stream)

        client2 = AsyncContextDev(
            base_url=base_url,
            api_key="ctxt_test",
            max_retries=2,
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(timeout_handler)),
        )
        try:
            async with client2.web.with_streaming_response.scrape(url="https://example.com") as resp:
                page = await resp.parse()
                assert page.markdown is not None
                assert page.markdown.data == "async ok"
            assert len(timeout_streams) == 2
            assert all(s.closed for s in timeout_streams)
        finally:
            await client2.close()

        terminal_streams: list[_TrackingAsyncStream] = []

        async def terminal_handler(_request: httpx.Request) -> httpx.Response:
            stream = _TrackingAsyncStream(b"", fail_with=httpx.ReadTimeout("async read timeout"))
            terminal_streams.append(stream)
            return httpx.Response(
                429,
                headers={"Retry-After": "3600", "content-type": "application/json"},
                stream=stream,
            )

        client3 = AsyncContextDev(
            base_url=base_url,
            api_key="ctxt_test",
            max_retries=3,
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(terminal_handler)),
        )
        try:
            with pytest.raises(RateLimitError):
                async with client3.web.with_streaming_response.scrape(url="https://example.com"):
                    pass
            assert len(terminal_streams) == 1
            assert terminal_streams[0].closed is True
        finally:
            await client3.close()
