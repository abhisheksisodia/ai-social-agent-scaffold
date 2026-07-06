from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .graph import build_graph

graph = build_graph()


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(title="Social Agent", lifespan=lifespan)


class RunRequest(BaseModel):
    market: str
    campaign_brief: str
    thread_id: str = "default"


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/run")
def run_agent(req: RunRequest):
    """Run the full social agent pipeline for a given market."""
    config = {"configurable": {"thread_id": req.thread_id}}
    initial_state = {
        "market": req.market,
        "campaign_brief": req.campaign_brief,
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
    result = graph.invoke(initial_state, config=config)
    return {
        "thread_id": req.thread_id,
        "market": req.market,
        "trend_brief": result.get("trend_brief"),
        "content_brief": result.get("content_brief"),
        "draft_captions": result.get("draft_captions"),
        "schedule": result.get("schedule"),
        "analytics_report": result.get("analytics_report"),
        "approvals": result.get("approvals"),
        "messages": result.get("messages"),
    }


@app.post("/slack/actions")
async def slack_action(payload: dict):
    """Webhook endpoint for resuming graph threads after Slack approval."""
    thread_id = payload.get("thread_id")
    gate = payload.get("gate")
    approved = payload.get("action") == "approve"
    if not thread_id or not gate:
        raise HTTPException(status_code=400, detail="thread_id and gate required")
    config = {"configurable": {"thread_id": thread_id}}
    graph.invoke({"approvals": {gate: approved}}, config=config)
    return {"status": "resumed", "gate": gate, "approved": approved}
