import os
from langgraph.graph import StateGraph, END
from langgraph.types import interrupt

from ..state import AgentState
from ..tools.sprout import fetch_analytics

STUB_APPROVE_ALL = os.getenv("STUB_APPROVE_ALL", "true").lower() == "true"


def performance_node(state: AgentState) -> dict:
    analytics = fetch_analytics.invoke({"market": state["market"], "days": 7})
    report = (
        f"Performance report for {state['market']} (last 7 days):\n"
        f"- Impressions: {analytics['total_impressions']:,}\n"
        f"- Engagements: {analytics['total_engagements']:,}\n"
        f"- Engagement rate: {analytics['engagement_rate']:.1%}\n"
        f"- Top post: {analytics['top_post']}"
    )
    return {
        "analytics_report": report,
        "messages": ["Performance report generated"],
    }


def approval_gate_5(state: AgentState) -> dict:
    """Gate 5: human reviews performance report."""
    if STUB_APPROVE_ALL:
        return {"approvals": {"performance_report": True}}
    approved = interrupt(
        {
            "gate": "performance_report_review",
            "message": f"Performance report:\n\n{state['analytics_report']}\n\nAcknowledge?",
        }
    )
    return {"approvals": {"performance_report": approved}}


def build_performance_graph() -> StateGraph:
    g = StateGraph(AgentState)
    g.add_node("performance", performance_node)
    g.add_node("gate_5", approval_gate_5)
    g.set_entry_point("performance")
    g.add_edge("performance", "gate_5")
    g.add_edge("gate_5", END)
    return g.compile()
