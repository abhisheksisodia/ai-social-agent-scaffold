import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

app = App(token=os.getenv("SLACK_BOT_TOKEN", "stub-token"))


@app.message("run social agent")
def handle_run(message, say):
    """Trigger the agent from a Slack message."""
    say(
        text="Starting social agent pipeline...",
        thread_ts=message["ts"],
    )


def start_socket_mode():
    handler = SocketModeHandler(app, os.getenv("SLACK_APP_TOKEN", ""))
    handler.start()
