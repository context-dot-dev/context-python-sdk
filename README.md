# [![Context.dev Python SDK](https://raw.githubusercontent.com/context-dot-dev/context-python-sdk/main/docs/assets/context-dev-python-sdk.png)](https://www.context.dev/)

<!-- prettier-ignore -->
<p align="center">
  <a href="https://pypi.org/project/context.dev/"><img alt="PyPI version" src="https://shieldcn.dev/pypi/v/context.dev.svg?label=pypi%20%28stable%29&amp;size=xs&amp;variant=secondary"></a>
</p>

<p align="center">
  <a href="https://link.context.dev/linkedingh"><picture><source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Follow_us_on_LinkedIn-0A66C2.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=ri:FaLinkedin"><img alt="Follow us on LinkedIn" src="https://shieldcn.dev/badge/Follow_us_on_LinkedIn-0A66C2.svg?size=xs&amp;logoColor=fff&amp;logo=ri:FaLinkedin"></picture></a>
  <a href="https://link.context.dev/xgh"><picture><source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Follow_us_on_X-000000.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=x"><img alt="Follow us on X" src="https://shieldcn.dev/badge/Follow_us_on_X-000000.svg?size=xs&amp;logoColor=fff&amp;logo=x"></picture></a>
  <a href="https://link.context.dev/contextgh"><picture><source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Visit_Context.dev-2563EB.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=data:image/svg%2Bxml;base64%2CPHN2ZyB2aWV3Qm94PSIwIDAgNzcyLjMyIDUzMS4yIj48cGF0aCBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik0yODcuNTYsMEg3NDUuMjZBMjcuMDYsMjcuMDYsMCwwLDEsNzcyLjMyLDI3LjA2VjQ4NC43N0EyNy4wNiwyNy4wNiwwLDAsMSw3NDUuMjYsNTExLjgzSDI4NC41MUEyNC4wMSwyNC4wMSwwLDAsMSwyNjAuNSw0ODcuODJWMjcuMDZBMjcuMDYsMjcuMDYsMCwwLDEsMjg3LjU2LDBaTTI2MC41LDM1OC4yOGExNTMuNTUsMTUzLjU1LDAsMSwwLDMwNy4xLDBhMTUzLjU1LDE1My41NSwwLDEsMCwtMzA3LjEsMFoiLz48Y2lyY2xlIGN4PSIxNTMuNTUiIGN5PSIzNzcuNjQiIHI9IjE1My41NSIvPjwvc3ZnPg%3D%3D"><img alt="Visit Context.dev" src="https://shieldcn.dev/badge/Visit_Context.dev-2563EB.svg?size=xs&amp;logoColor=fff&amp;logo=data:image/svg%2Bxml;base64%2CPHN2ZyB2aWV3Qm94PSIwIDAgNzcyLjMyIDUzMS4yIj48cGF0aCBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik0yODcuNTYsMEg3NDUuMjZBMjcuMDYsMjcuMDYsMCwwLDEsNzcyLjMyLDI3LjA2VjQ4NC43N0EyNy4wNiwyNy4wNiwwLDAsMSw3NDUuMjYsNTExLjgzSDI4NC41MUEyNC4wMSwyNC4wMSwwLDAsMSwyNjAuNSw0ODcuODJWMjcuMDZBMjcuMDYsMjcuMDYsMCwwLDEsMjg3LjU2LDBaTTI2MC41LDM1OC4yOGExNTMuNTUsMTUzLjU1LDAsMSwwLDMwNy4xLDBhMTUzLjU1LDE1My41NSwwLDEsMCwtMzA3LjEsMFoiLz48Y2lyY2xlIGN4PSIxNTMuNTUiIGN5PSIzNzcuNjQiIHI9IjE1My41NSIvPjwvc3ZnPg%3D%3D"></picture></a>
</p>

Context.dev lets AI agents search the live web, read pages as Markdown, and get answers with sources. Every web page scrape includes JavaScript rendering, stealth mode, and automatic proxy selection at no extra charge. Context.dev reports a [99.96% scrape success rate](https://www.context.dev/).

This is the official Python SDK. Use it to scrape a single page, map a site, look up brand assets, monitor changes, or crawl and scrape pages in batches.

## Installation

With Python 3.9 or later, run this command in your project directory.

```sh
python -m pip install context.dev
```

## Usage

You can try Scrape and Search without an API key. These requests are free and rate limited. For the other examples, [get an API key](https://www.context.dev/dashboard/api-keys) and set `CONTEXT_DEV_API_KEY` on your server. The SDK reads it automatically.

Save any example as `example.py` and run `python example.py`. Use `ContextDev` in synchronous code or [`AsyncContextDev` with asyncio](#async-usage).

### Scrape

[Read a page](https://docs.context.dev/api-reference/web-scraping/scrape) as Markdown. Replace `https://example.com` with the URL you want to read.

```python
from context.dev import ContextDev

client = ContextDev()
page = client.web.scrape(url="https://example.com", formats={"markdown": True})

if not page.markdown.success:
    raise RuntimeError(page.markdown.message)
print(page.markdown.data)
```

`page.url` is the final URL after redirects. Each requested format has its own `success` flag. If `page.is_partial` is true, check each format’s `error_code` and `message` before using its data.

#### Async usage

`AsyncContextDev` exposes the same methods as `ContextDev`. Await each call and reuse the client across requests. The `async with` block closes its connections when you finish.

```python
import asyncio

from context.dev import AsyncContextDev


async def main() -> None:
    async with AsyncContextDev() as client:
        page = await client.web.scrape(
            url="https://example.com",
            formats={"markdown": True},
        )
        if not page.markdown.success:
            raise RuntimeError(page.markdown.message)
        print(page.markdown.data)


asyncio.run(main())
```

In a notebook with a running event loop, replace `asyncio.run(main())` with `await main()`. For synchronous code, `with ContextDev() as client:` also closes connections on exit.

<details>
<summary>Use aiohttp instead of the default HTTPX client</summary>

Run `python -m pip install "context.dev[aiohttp]"`, import `DefaultAioHttpClient` from `context.dev`, and pass `http_client=DefaultAioHttpClient()` to `AsyncContextDev` inside `main()`.

</details>

<details>
<summary>Python types, response headers, and exceptions</summary>

- Nested parameters are `TypedDict` values. Use snake_case keys, for example `shared_params={"main_content_only": True}`.
- Responses are Pydantic models. Use `page.to_dict()` or `page.to_json()` to serialize a response. When a field such as `page.markdown.data` is `None`, check `"data" in page.markdown.model_fields_set` to distinguish an explicit null from an omitted field.
- To inspect HTTP headers, call `client.web.with_raw_response.scrape(...)`. Read `response.headers` and use `response.parse()` to get the page. With the async client, await both the request and `response.parse()`.
- Catch `context.dev.APIConnectionError` for transport failures and `context.dev.APIStatusError` for HTTP errors. The latter exposes `status_code` and `response`.
- Both clients accept `timeout` in seconds or an `httpx.Timeout`. The defaults are 120 seconds with a 5-second connect timeout and two retries for transient failures. Use `client.with_options(max_retries=0).web.scrape(...)` to disable retries for a call.

</details>

### Search

[Search the web](https://docs.context.dev/api-reference/web-scraping/search) for up to three pages on MDN. Without a key, you can request up to 10 web results.

```python
from context.dev import ContextDev

client = ContextDev()
search = client.search(
    query="MDN AbortController",
    index={"id": "web", "include_domains": ["developer.mozilla.org"]},
    limit=3,
)

for result in search.results:
    print(result.title, result.url)
```

Results are ranked by relevance. To verify a claim, pass the result’s `url` to [Scrape](#scrape) and read the supporting passage.

### Map

[Discover URLs](https://docs.context.dev/api-reference/web-scraping/map) on one domain. Use `max_links` to limit the number of links returned.

```python
from context.dev import ContextDev

client = ContextDev()
site = client.web.map_urls(domain="docs.context.dev", max_links=10)
if site.partial:
    print("The map is incomplete.")
for link in site.urls:
    print(link.url, link.title)
```

Page titles can be missing. To read selected URLs, pass them to [Batch scrape](#batch-scrape).

### Answer

[Research a question](https://docs.context.dev/api-reference/web-extraction/answers) across sources. Give `json_format` an example of the output you want.

```python
from context.dev import ContextDev

client = ContextDev()
answer = client.web.answers(
    task="Which Python versions does the Context.dev SDK support? Use docs.context.dev.",
    json_format={"minimum_python_version": ""},
    mode="fast",
)

if answer.partial:
    print("The answer is incomplete.")
print(answer.json_content, answer.sources)
```

Missing values can be `None`. Check the listed sources before citing a specific claim.

### Brand

[Look up a company](https://docs.context.dev/api-reference/brand-intelligence/brand) by domain to get its name, logos, and colors.

```python
from context.dev import ContextDev

client = ContextDev()
result = client.brand.lookup(type="by_domain", domain="stripe.com")
if result.partial:
    print("Some brand fields may be missing.")
print(result.brand.name, result.brand.logos, result.brand.colors)
```

For a company name, use `client.brand.lookup(type="by_name", name="Stripe")`.

### Monitor

[Watch a page](https://docs.context.dev/api-reference/monitors/create) for changes. **Running this example starts a recurring daily check that can consume credits.** The first run records a baseline.

```python
from context.dev import ContextDev

client = ContextDev()
monitor = client.monitors.create(
    name="Context.dev pricing",
    target={"type": "page", "url": "https://www.context.dev/pricing"},
    schedule={"type": "interval", "frequency": 1, "unit": "days"},
)
print(monitor.id, monitor.status)
```

Save `monitor.id`. Read changes with `client.monitors.list_changes(monitor.id)` or pause checks with `client.monitors.update(monitor.id, status="paused")`.

### Batch crawl

Start with one URL and [follow links in the background](https://docs.context.dev/api-reference/batches/submit). This example fetches up to five pages, at most one link away from the starting page.

```python
from context.dev import ContextDev

client = ContextDev()
batch = client.batch.submit(
    input={
        "mode": "crawl",
        "data": {
            "source": {
                "type": "start_url",
                "url": "https://docs.context.dev",
                "controls": {"max_urls": 5, "max_depth": 1},
            },
            "formats": {"markdown": True},
        },
    }
)
print(batch.id, batch.status)
```

`max_urls` sets the page budget. Context.dev reserves credits for that many pages and refunds unused credits. Save `batch.id` to [check progress and read results](https://docs.context.dev/batches/results.md#check-status).

### Batch scrape

[Queue a list of known URLs](https://docs.context.dev/api-reference/batches/submit). The batch processes only the pages you supply.

```python
from context.dev import ContextDev

client = ContextDev()
batch = client.batch.submit(
    input={
        "mode": "scrape",
        "data": {
            "urls": [{"url": "https://example.com"}, {"url": "https://example.org"}],
            "formats": {"markdown": True},
        },
    }
)
print(batch.id, batch.status)
```

For either batch mode, check `client.batch.retrieve(batch.id)`. When `status` is `completed`, call `client.batch.get_results(batch.id)`. Read `data` for individual results and pass `next_cursor` as `cursor` to fetch the next page.

---

[MIT License](https://github.com/context-dot-dev/context-python-sdk/blob/main/LICENSE)
