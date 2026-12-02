# Changelog

All notable changes to `scrapier-bluesky-posts` are recorded here. This
project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `bluesky-user-posts` endpoint.

### Added

- `BlueskyPosts` and `AsyncBlueskyPosts`, with identical surfaces.
- `posts`, `iter_posts` and `posts_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- Accepted values exported as `FILTER_VALUES`, so a caller can validate before spending a request.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-bluesky-posts` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `account` for the wire's `handles`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **``include_pins`` adds a row rather than reordering one.** A pinned
post appears both pinned and in its chronological place, so a walk with
pins on can hand you the same post twice. The rows say which is which --
``is_pinned`` and ``is_pinned_copy`` -- so filter on ``is_pinned_copy``
or deduplicate on ``uri``.

- The post text is lifted to ``text`` for convenience, and the whole
nested object stays available under ``post`` if you need the raw shape.

- ``duration_seconds`` is best-effort. Bluesky does not always expose a
video's length, so the field can be absent on a post that clearly has
video.

- ``filter`` is Bluesky's own feed selector, so
``posts_and_author_threads`` -- the default -- includes the account's
own thread replies but not its replies to other people.

[0.1.0]: https://github.com/devscraper-007/scrapier-bluesky-posts/releases/tag/v0.1.0
