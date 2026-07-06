import os
from langgraph.graph import StateGraph, END
from langgraph.types import interrupt

from ..state import AgentState
from ..tools.sprout import schedule_posts
from ..tools.publishing import publish_posts

STUB_APPROVE_ALL = os.getenv("STUB_APPROVE_ALL", "true").lower() == "true"


def ops_node(state: AgentState) -> dict:
    posts = [
        {"platform": "instagram", "caption": c, "visual": v}
        for c, v in zip(
            state.get("draft_captions", []),
            state.get("visual_concepts", []),
        )
    ]
    schedule = schedule_posts.invoke({"posts": posts, "market": state["market"]})
    return {
        "schedule": schedule,
        "messages": [f"Ops: {len(schedule)} posts scheduled"],
    }


def approval_gate_4(state: AgentState) -> dict:
    """Gate 4: human approves the posting schedule."""
    if STUB_APPROVE_ALL:
        return {"approvals": {"schedule": True}}
    schedule_text = "\n".join(
        f"- {p['post_time']}: {p['caption'][:60]}..." for p in state.get("schedule", [])
    )
    approved = interrupt(
        {
            "gate": "schedule_approval",
            "message": f"Proposed schedule:\n\n{schedule_text}\n\nApprove to publish?",
        }
    )
    return {"approvals": {"schedule": approved}}


def publish_node(state: AgentState) -> dict:
    results = publish_posts.invoke({"schedule": state.get("schedule", [])})
    return {
        "publish_results": results,
        "messages": [f"Published {len(results)} posts"],
    }


def build_ops_graph() -> StateGraph:
    g = StateGraph(AgentState)
    g.add_node("ops", ops_node)
    g.add_node("gate_4", approval_gate_4)
    g.add_node("publish", publish_node)
    g.set_entry_point("ops")
    g.add_edge("ops", "gate_4")
    g.add_edge("gate_4", "publish")
    g.add_edge("publish", END)
    return g.compile()
