import os
from langchain_core.tools import tool

USE_STUBS = os.getenv("USE_STUBS", "true").lower() == "true"

STUB_EDITORIAL_RESPONSE = {
    "status": "ok",
    "guidelines": [
        "Keep captions under 150 characters for Instagram",
        "Always include a call-to-action",
        "Use brand voice: warm, inviting, local",
    ],
    "approved_hashtags": ["#OpenTable", "#DineOut", "#FoodieFinds"],
}


@tool
def fetch_editorial_guidelines(market: str) -> dict:
    """Fetch editorial content guidelines and approved hashtags from the Editorial Pipeline."""
    if USE_STUBS:
        return STUB_EDITORIAL_RESPONSE
    # Real: GET {EDITORIAL_API_BASE_URL}/guidelines?market={market} (OTAB-557)
    raise NotImplementedError("Editorial API credentials not yet provisioned")
