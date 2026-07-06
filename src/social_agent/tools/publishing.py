import os
from langchain_core.tools import tool

USE_STUBS = os.getenv("USE_STUBS", "true").lower() == "true"

STUB_PUBLISH_RESULT = [
    {"platform": "instagram", "status": "published", "post_id": "stub-post-001"},
    {"platform": "instagram", "status": "published", "post_id": "stub-post-002"},
]


@tool
def publish_posts(schedule: list[dict]) -> list[dict]:
    """Publish scheduled posts via ManyChat or native platform API."""
    if USE_STUBS:
        return STUB_PUBLISH_RESULT
    raise NotImplementedError("ManyChat/publishing credentials not yet provisioned")
