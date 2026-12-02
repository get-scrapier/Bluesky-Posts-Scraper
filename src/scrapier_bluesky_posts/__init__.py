"""Official Python client for the Scrapier ``bluesky-user-posts`` endpoint.

Scrape a Bluesky account's posts, with media and reply filtering.

Walks an account's posts, with Bluesky's own feed filters for replies,
media and video.

::

    from scrapier_bluesky_posts import BlueskyPosts

    client = BlueskyPosts(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    for post in client.iter_posts("bsky.app",
                                  filter="posts_with_media",
                                  max_items=100):
        print(post["created_at"], post["like_count"], post["text"])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncBlueskyPosts` is the same surface, awaited.

One package per endpoint: this one wraps ``bluesky-user-posts`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY, FILTER_VALUES
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncBlueskyPosts
from .client import BlueskyPosts
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "BlueskyPosts",
    "AsyncBlueskyPosts",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
    "FILTER_VALUES",
]
