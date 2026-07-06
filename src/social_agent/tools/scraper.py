import os
from langchain_core.tools import tool

USE_STUBS = os.getenv("USE_STUBS", "true").lower() == "true"

STUB_COMPETITOR_POSTS = [
    {
        "platform": "instagram",
        "handle": "@competitor_a",
        "caption": "Summer dining is here — book your table now!",
        "likes": 1240,
        "comments": 34,
    },
    {
        "platform": "instagram",
        "handle": "@competitor_b",
        "caption": "New seasonal menu alert — fresh and local ingredients.",
        "likes": 880,
        "comments": 21,
    },
    {
        "platform": "instagram",
        "handle": "@competitor_c",
        "caption": "Behind the scenes with our head chef. Swipe to see the magic.",
        "likes": 2100,
        "comments": 87,
    },
]

STUB_TRENDING_TOPICS = [
    "outdoor dining",
    "summer menus",
    "sustainable restaurants",
    "chef spotlight",
    "local ingredients",
]


@tool
def fetch_competitor_posts(market: str, hashtags: list[str]) -> list[dict]:
    """Fetch recent competitor posts for a given market and hashtag set."""
    if USE_STUBS:
        return STUB_COMPETITOR_POSTS
    # Real: BrightData or Tavily call goes here (OTAB-555)
    raise NotImplementedError("Scraper credentials not yet provisioned")


@tool
def fetch_trending_topics(market: str) -> list[str]:
    """Fetch trending topics relevant to dining/hospitality for a market."""
    if USE_STUBS:
        return STUB_TRENDING_TOPICS
    # Real: Tavily trending search
    raise NotImplementedError("Tavily credentials not yet provisioned")
