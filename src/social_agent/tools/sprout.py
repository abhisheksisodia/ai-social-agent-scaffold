import os
from langchain_core.tools import tool

USE_STUBS = os.getenv("USE_STUBS", "true").lower() == "true"

STUB_SCHEDULE = [
    {"platform": "instagram", "post_time": "2026-07-10T12:00:00Z", "caption": "stub caption 1"},
    {"platform": "instagram", "post_time": "2026-07-12T18:00:00Z", "caption": "stub caption 2"},
]

STUB_ANALYTICS = {
    "total_impressions": 14200,
    "total_engagements": 830,
    "engagement_rate": 0.058,
    "top_post": "stub caption 1",
}


@tool
def schedule_posts(posts: list[dict], market: str) -> list[dict]:
    """Schedule social media posts via Sprout Social for a given market."""
    if USE_STUBS:
        return STUB_SCHEDULE
    raise NotImplementedError("Sprout Social credentials not yet provisioned")


@tool
def fetch_analytics(market: str, days: int = 7) -> dict:
    """Fetch post performance analytics from Sprout Social."""
    if USE_STUBS:
        return STUB_ANALYTICS
    raise NotImplementedError("Sprout Social credentials not yet provisioned")
