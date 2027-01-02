import httpx

from context.dev import ContextDev, AsyncContextDev


def respond(request: httpx.Request) -> httpx.Response:
    assert request.url.params["stream"] == "true"
    if "Last-Event-ID" in request.headers:
        assert request.headers["Last-Event-ID"] == "queued"
        data = b'data: {"id":"finished","type":"run.finished"}\n\n'
    else:
        data = b'data: {"id":"queued","type":"run.queued"}\n\n: keep-alive\n\ndata: {'
    return httpx.Response(200, headers={"Content-Type": "text/event-stream"}, content=data)


def test_stream() -> None:
    with ContextDev(http_client=httpx.Client(transport=httpx.MockTransport(respond))) as client:
        assert [event.id for event in client.agent.stream("run")] == ["queued", "finished"]


async def test_async_stream() -> None:
    async with AsyncContextDev(http_client=httpx.AsyncClient(transport=httpx.MockTransport(respond))) as client:
        assert [event.id async for event in client.agent.stream("run")] == ["queued", "finished"]
