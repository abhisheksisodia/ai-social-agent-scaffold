import os
from langchain_core.tools import tool

USE_STUBS = os.getenv("USE_STUBS", "true").lower() == "true"

STUB_CASPER_RESPONSE = {
    "status": "accepted",
    "brief_id": "stub-brief-001",
    "message": "Brief received by Casper (stub). No actual webhook call made.",
}


@tool
def send_brief_to_casper(brief: str, campaign_id: str) -> dict:
    """Send a content brief to the Casper agent via HTTP webhook for review."""
    if USE_STUBS:
        return STUB_CASPER_RESPONSE
    # Real: POST to CASPER_WEBHOOK_URL (OTAB-556)
    raise NotImplementedError("Casper webhook URL not yet provisioned")
