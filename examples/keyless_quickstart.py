#!/usr/bin/env -S uv run python
"""Keyless quickstart for Context.dev `/web/search` and `/web/scrape`.

Run without setting `CONTEXT_DEV_API_KEY` (or even when it is set in your
environment) by passing `api_key=""`:

    uv run python examples/keyless_quickstart.py
"""

from __future__ import annotations

import sys

from context.dev import ContextDev, RateLimitError


def main() -> None:
    # Passing `api_key=""` opts into explicitly keyless requests even if
    # `CONTEXT_DEV_API_KEY` is exported in your shell environment.
    client = ContextDev(api_key="")

    try:
        raw_search = client.web.with_raw_response.search(query="Context.dev API documentation")
        search = raw_search.parse()
        remaining = raw_search.headers.get("x-ratelimit-remaining", "unknown")
        sys.stdout.write(f"Search succeeded (X-RateLimit-Remaining: {remaining})\n")
        if search.results:
            first = search.results[0]
            sys.stdout.write(f"Top result: {first.title} ({first.url})\n")

        page = client.web.scrape(url="https://example.com", formats={"markdown": True})
        markdown_text = page.markdown.data if page.markdown and page.markdown.data else ""
        sys.stdout.write(f"Scraped {len(markdown_text)} characters of markdown from https://example.com\n")
    except RateLimitError as err:
        # `KEYLESS_LIMIT_REACHED` and long `Retry-After` (> 60s) responses fail fast
        # (unless the server explicitly overrides via `x-should-retry: true`) so you
        # can prompt the user to configure an API key.
        retry_after = err.response.headers.get("retry-after")
        sys.stdout.write(f"Rate limited ({err.status_code}): {err.message}\n")
        if retry_after:
            sys.stdout.write(f"Retry-After: {retry_after}\n")
    finally:
        client.close()


if __name__ == "__main__":
    main()
