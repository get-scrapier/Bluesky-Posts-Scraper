[![Bluesky Posts Scraper API by Scrapier](assets/banner.svg)](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=bluesky-posts-scraper)

# Bluesky Posts Scraper for Python

Scrape a Bluesky account's posts to JSON, with likes and media, filtered by replies, media or video. Built on the [Scrapier API](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=bluesky-posts-scraper):
one HTTPS request, no headless browser to run, no parser to maintain.

[![tests](https://github.com/get-scrapier/Bluesky-Posts-Scraper/actions/workflows/test.yml/badge.svg)](https://github.com/get-scrapier/Bluesky-Posts-Scraper/actions/workflows/test.yml)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)](pyproject.toml)
[![Get a free API key](https://img.shields.io/badge/Get_a_free_API_key-F4511E)](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=bluesky-posts-scraper)

[Quickstart](#quickstart) · [Fields](#what-it-does) · [CLI](#command-line) · [FAQ](#faq)

## Quickstart

1. Get an API key from the [Scrapier dashboard](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=bluesky-posts-scraper). No credit card needed to start.
2. Install:

   ```bash
   pip install git+https://github.com/get-scrapier/Bluesky-Posts-Scraper
   ```

3. Run:

```python
from scrapier_bluesky_posts import BlueskyPosts

client = BlueskyPosts(api_key="sk_live_...")   # or set SCRAPIER_API_KEY

for post in client.iter_posts("bsky.app",
                              filter="posts_with_media",
                              max_items=100):
    print(post["created_at"], post["like_count"], post["text"])
```

The same code is in [`examples/quickstart.py`](examples/quickstart.py).

## Use cases

- **Brand monitoring**
- **Social research**
- **Creator tracking**
- **Dataset building**

## What it does

Walks an account's posts, with Bluesky's own feed filters for replies,
media and video.

Wraps the Scrapier `bluesky-user-posts` endpoint.

## Three ways to call

```python
# 1. A list. For scripts and one-liners.
rows = client.posts(account, max_items=100)

# 2. A generator. Streams, so you can stop early and stop paying.
for row in client.iter_posts(account):
    handle(row)

# 3. A page at a time. You hold the cursor, so you can resume later.
page = client.posts_page(account)
save(page.items)
while page.has_more:
    page = client.posts_page(cursor=page.next_cursor)
    save(page.items)
```

A `Page` carries the rows plus the envelope:

```python
page.items          # the rows
page.next_cursor    # opaque string, or None
page.has_more       # bool
page.raw_responses  # upstream payloads, when raw_data=True
page.data           # the whole envelope
len(page)           # number of rows
```

## Fields you actually get back

Observed on live responses, not copied from a schema.

| Field | Notes |
|---|---|
| `text` | the post text, lifted to the top level for you |
| `uri`, `cid`, `post_id`, `url` | the AT Protocol identifiers and the link |
| `post` | the whole nested post object, if you want the raw shape |
| `published_at` | when -- **not ``created_at``** |
| `author_handle`, `author_did`, `author_display_name` | who posted it |
| `like_count`, `bookmark_count` | engagement on the post |
| `computed` | ``engagement_rate``, ``language``, ``content_category``, ``estimated_reach`` |
| `media_urls`, `thumbnail_url` | attached media |
| `is_reply`, `is_repost`, `is_pinned`, `is_pinned_copy` | what kind of row |
| `duration_seconds` | video length, when ``video_duration`` is on |
| `account_followers_count`, `account_posts_count` | the account's own totals, repeated on every row |
| `filter`, `position` | echo your request and the row index |

## Options

| Argument | What it does |
|---|---|
| `filter` | Which of Bluesky's own feed views to read. One of: `posts_and_author_threads`, `posts_no_replies`, `posts_with_replies`, `posts_with_media`, `posts_with_video`. |
| `include_pins` | Include the account's pinned post. **Adds an extra row** -- see the quirks. |
| `compute_metrics` | Have the server work out the derived engagement figures rather than leaving you to. Costs time on a large walk. |
| `video_duration` | Look up how long each video runs. Best-effort: Bluesky does not always expose it. |

## Quirks worth knowing

**``include_pins`` adds a row rather than reordering one.** A pinned
post appears both pinned and in its chronological place, so a walk with
pins on can hand you the same post twice. The rows say which is which --
``is_pinned`` and ``is_pinned_copy`` -- so filter on ``is_pinned_copy``
or deduplicate on ``uri``.

The post text is lifted to ``text`` for convenience, and the whole
nested object stays available under ``post`` if you need the raw shape.

``duration_seconds`` is best-effort. Bluesky does not always expose a
video's length, so the field can be absent on a post that clearly has
video.

``filter`` is Bluesky's own feed selector, so
``posts_and_author_threads`` -- the default -- includes the account's
own thread replies but not its replies to other people.

## Controlling what you spend

Each page is a billable request, so bound a broad walk:

```python
client.posts(account, max_items=200)   # stop after 200 rows
client.posts(account, max_pages=5)     # stop after 5 requests
```

`max_items` truncates mid-page rather than buying another page to fill a
quota. Checking your balance is free:

```python
print(client.credits())
print(client.account())
```

## Async

`AsyncBlueskyPosts` exposes every method `BlueskyPosts` does, with
identical arguments.

```python
import asyncio
from scrapier_bluesky_posts import AsyncBlueskyPosts

async def main():
    async with AsyncBlueskyPosts() as client:
        rows = await client.posts(account)

asyncio.run(main())
```

## Bulk jobs

For hundreds of inputs, submit one background job instead of paging:

```python
job = client.bulk([...], max_items=1000)   # up to 10,000 per input
print(job.job_id, job.status)

rows = job.wait(timeout=1800, poll_interval=5)
```

Reattach from another process with `client.job(job_id)`, then read
`job.data`.

Submits are deduplicated server-side on the request parameters, so an
identical submit returns the job the first one created — including when
that job **failed**. Vary a parameter to force a fresh attempt.

## Errors

Everything derives from `ScrapierError`, so one `except` can catch the
lot while you still get to be specific when it matters.

```python
from scrapier_bluesky_posts import InsufficientCreditsError, RateLimitError, ScrapierError

try:
    rows = client.posts(account)
except InsufficientCreditsError as exc:
    print(f"out of credits: {exc.balance} left, {exc.required} needed")
except RateLimitError as exc:
    print(f"slow down for {exc.retry_after}s")
except ScrapierError as exc:
    print(f"something else: {exc}")
```

| Exception | When |
|---|---|
| `ConfigurationError` | no API key, or a reserved parameter was passed |
| `TransportError` | the request never got a response |
| `BadRequestError` | 400 — bad input |
| `AuthenticationError` | 401 — bad or missing key |
| `InsufficientCreditsError` | 402 with a balance — carries `.balance` and `.required` |
| `NotFoundError` | 404 |
| `RateLimitError` | 429 — carries `.retry_after` |
| `ScrapeTimeoutError` | 504 — the scrape itself ran out of time |
| `ServiceUnavailableError` | 503 |
| `ServerError` | 5xx |
| `JobFailedError` | a bulk job finished in `failed` — carries `.errors` |
| `APIError` | the base for anything with a status code |

429, 503, 5xx and transport failures are retried automatically with
jittered backoff that honours `Retry-After`. 400, 401, 404 and a 402
about your balance are not — retrying those only wastes time.

## Command line

```bash
export SCRAPIER_API_KEY=sk_live_...

scrapier-bluesky-posts <account> --max-items 50 --jsonl
```

JSON on stdout and nothing else, so it pipes. Global flags (`--api-key`,
`--base-url`, `--timeout`, `--jsonl`, `--indent`) work anywhere on the
line. Exit codes: `0` success, `2` usage or configuration, `3` API
error.

## Client reference

```python
BlueskyPosts(
    api_key=None,        # falls back to $SCRAPIER_API_KEY
    base_url=None,       # falls back to $SCRAPIER_BASE_URL, then the default
    timeout=150.0,
    max_retries=3,       # for 429/503/5xx and transport failures
    http_client=None,    # bring your own httpx.Client
)
```

The key is sent in the `X-API-Key` header only — never in a URL or a
request body, so it will not end up in a proxy log.

Every call also accepts `method="GET"` if you would rather the
parameters went in the query string, `use_proxy=True` to route the
scrape through Scrapier's proxy pool, and `raw_data=True` to get the
upstream payloads instead of parsed rows.

Python 3.9+. The only dependency is `httpx`. Ships `py.typed`.

## FAQ

### Is this Bluesky Posts Scraper free?
The client code is MIT-licensed. It needs a Scrapier API key, and requests are
billed in credits; failed requests are not billed. See
[pricing](https://scrapier.io/pricing?utm_source=github&utm_medium=referral&utm_content=bluesky-posts-scraper). You can start without a credit card.

### Do I need proxies or a headless browser?
No. The scrape runs on Scrapier's servers and returns JSON.

### How do I scrape in bulk?
Use [bulk jobs](#bulk-jobs): submit many inputs as one background job, then `job.wait()`.

### Can an AI agent use this?
Yes. See [`AGENTS.md`](AGENTS.md), or connect the
[Scrapier MCP server](https://docs.scrapier.io/ai/mcp/?utm_source=github&utm_medium=referral&utm_content=bluesky-posts-scraper).

## More from Scrapier

180+ endpoints across 35+ platforms: [browse them all](https://github.com/get-scrapier).

## Support

[Open an issue](https://github.com/get-scrapier/Bluesky-Posts-Scraper/issues) or read the [docs](https://docs.scrapier.io/?utm_source=github&utm_medium=referral&utm_content=bluesky-posts-scraper).

## License

MIT. See [LICENSE](LICENSE).
