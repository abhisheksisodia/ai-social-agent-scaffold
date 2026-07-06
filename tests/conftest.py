import os
import pytest

# Force stub mode for all tests
os.environ["USE_STUBS"] = "true"
os.environ["STUB_APPROVE_ALL"] = "true"


@pytest.fixture
def base_state():
    return {
        "market": "UK",
        "campaign_brief": "Summer dining campaign targeting young professionals",
        "competitor_posts": [],
        "trending_topics": [],
        "trend_brief": "",
        "content_brief": "",
        "draft_captions": [],
        "visual_concepts": [],
        "schedule": [],
        "publish_results": [],
        "analytics_report": "",
        "approvals": {},
        "messages": [],
    }
