"""Bluesky Posts Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_bluesky_posts import BlueskyPosts

client = BlueskyPosts()  # reads SCRAPIER_API_KEY

for post in client.iter_posts("bsky.app",
                              filter="posts_with_media",
                              max_items=100):
    print(post["created_at"], post["like_count"], post["text"])
