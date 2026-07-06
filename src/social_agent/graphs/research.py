import os
from langgraph.graph import StateGraph, END
from langgraph.types import interrupt

from ..state import AgentState
from ..tools.scraper import fetch_competitor_posts, fetch_trending_topics

STUB_APPROVE_ALL = os.getenv("STUB_APPROVE_ALL", "true").lower() == "true"


def research_node(state: AgentState) -> dict:
    posts = fetch_competitor_posts.invoke(
        {"market": state["market"], "hashtags": ["dining", "restaurant"]}
    )
    topics = fetch_trending_topics.invoke({"market": state["market"]})
    brief = (
        f"Market: {state['market']}. "
        f"Top trending topics: {', '.join(topics)}. "
        f"Analyzed {len(posts)} competitor posts."
    )
    return {
        "competitor_posts": posts,
        "trending_topics": topics,
        "trend_brief": brief,
        "messages": [f"Research complete for {state['market']}"],
    }


def approval_gate_1(state: AgentState) -> dict:
    """Gate 1: human approves the trend brief before editorial work begins."""
    if STUB_APPROVE_ALL:
        return {"approvals": {"trend_brief": True}}
    approved = interrupt(
        {
            "gate": "trend_brief_approval",
            "message": (
                f"Trend brief ready for *{state['market']}*:\n\n"
                f"{state['trend_brief']}\n\nApprove to continue to editorial?"
            ),
        }
    )
    return {"approvals": {"trend_brief": approved}}


def build_research_graph() -> StateGraph:
    g = StateGraph(AgentState)
    g.add_node("research", research_node)
    g.add_node("gate_1", approval_gate_1)
    g.set_entry_point("research")
    g.add_edge("research", "gate_1")
    g.add_edge("gate_1", END)
    return g.compile()
