import os
from .bot import app

SLACK_CHANNEL_ID = os.getenv("SLACK_CHANNEL_ID", "")


def post_approval_request(gate: str, message: str, thread_id: str):
    """Post an approval request to Slack with Approve/Reject buttons."""
    if not SLACK_CHANNEL_ID:
        print(f"[STUB] Approval gate '{gate}' skipped — no SLACK_CHANNEL_ID set")
        return
    app.client.chat_postMessage(
        channel=SLACK_CHANNEL_ID,
        text=message,
        blocks=[
            {"type": "section", "text": {"type": "mrkdwn", "text": message}},
            {
                "type": "actions",
                "elements": [
                    {
                        "type": "button",
                        "text": {"type": "plain_text", "text": "Approve"},
                        "style": "primary",
                        "action_id": "approve",
                        "value": f"{gate}|{thread_id}",
                    },
                    {
                        "type": "button",
                        "text": {"type": "plain_text", "text": "Reject"},
                        "style": "danger",
                        "action_id": "reject",
                        "value": f"{gate}|{thread_id}",
                    },
                ],
            },
        ],
    )
