"""The one endpoint this package wraps: ``bluesky-user-posts``.

It is cursor paginated: the cursor locks the input and every filter in.

``ITEMS_KEY`` is the envelope key holding the rows, taken from a live
response rather than from a schema.
"""
from __future__ import annotations

from typing import NamedTuple, Tuple

__all__ = [
    "Endpoint",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "TERMINAL_JOB_STATUSES",
    "BULK_INPUT_KEY",
    "FILTER_VALUES",
]


class Endpoint(NamedTuple):
    """Where to send, what to read back, and how long the server allows."""

    slug: str
    items_key: str
    timeout_sec: int
    paginated: bool


#: ``bluesky-user-posts`` - Bluesky User Posts.
ENDPOINT = Endpoint(
    slug="bluesky-user-posts",
    items_key="posts",
    timeout_sec=90,
    paginated=True,
)

#: Convenience aliases.
SLUG = ENDPOINT.slug
ITEMS_KEY = ENDPOINT.items_key

#: Statuses a v1 job never leaves.
TERMINAL_JOB_STATUSES = frozenset({"completed", "failed", "partial"})

#: What the array of inputs is called on the v1 job form.
BULK_INPUT_KEY = "handles"

# ── accepted values, so you can validate before spending a request ────

#: ``filter`` - Which of Bluesky's own feed views to read.
FILTER_VALUES: Tuple[str, ...] = (
    "posts_and_author_threads", "posts_no_replies", "posts_with_replies",
    "posts_with_media", "posts_with_video",
)
