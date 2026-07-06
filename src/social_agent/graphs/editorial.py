import os
from langgraph.graph import StateGraph, END
from langgraph.types import interrupt

from ..state import AgentState
from ..tools.editorial_api import fetch_editorial_guidelines
from ..tools.casper import send_brief_to_casper

STUB_APPROVE_ALL = os.getenv("STUB_APPROVE_ALL", "true").lower() == "true"


def editorial_node(state: AgentState) -> dict:
    guidelines = fetch_editorial_guidelines.invoke({"market": state["market"]})
    content_brief = (
        f"Content brief for {state['market']}. "
        f"Based on trends: {', '.join(state.get('trending_topics', [])[:3])}. "
        f"Guidelines: {'; '.join(guidelines.get('guidelines', []))}."
    )
    draft_captions = [
        f"Discover the best dining in {state['market']} this season. Book now!",
        f"Fresh flavours, local ingredients. Your next great meal is waiting. 🍽️",
        f"Join thousands of diners finding hidden gems every day.",
    ]
    visual_concepts = [
        "Hero shot: outdoor terrace at golden hour",
        "Close-up: seasonal dish with local garnish",
        "Lifestyle: group of friends laughing at table",
    ]
    return {
        "content_brief": content_brief,
        "draft_captions": draft_captions,
        "visual_concepts": visual_concepts,
        "messages": ["Editorial complete — content brief and captions drafted"],
    }


def approval_gate_2(state: AgentState) -> dict:
    """Gate 2: human approves the content brief."""
    if STUB_APPROVE_ALL:
        return {"approvals": {"content_brief": True}}
    approved = interrupt(
        {
            "gate": "content_brief_approval",
            "message": f"Content brief ready:\n\n{state['content_brief']}\n\nApprove?",
        }
    )
    return {"approvals": {"content_brief": approved}}


def approval_gate_3(state: AgentState) -> dict:
    """Gate 3: human approves draft captions."""
    if STUB_APPROVE_ALL:
        return {"approvals": {"draft_captions": True}}
    captions_text = "\n".join(f"{i+1}. {c}" for i, c in enumerate(state.get("draft_captions", [])))
    approved = interrupt(
        {
            "gate": "draft_captions_approval",
            "message": f"Draft captions for review:\n\n{captions_text}\n\nApprove?",
        }
    )
    return {"approvals": {"draft_captions": approved}}


def build_editorial_graph() -> StateGraph:
    g = StateGraph(AgentState)
    g.add_node("editorial", editorial_node)
    g.add_node("gate_2", approval_gate_2)
    g.add_node("gate_3", approval_gate_3)
    g.set_entry_point("editorial")
    g.add_edge("editorial", "gate_2")
    g.add_edge("gate_2", "gate_3")
    g.add_edge("gate_3", END)
    return g.compile()
