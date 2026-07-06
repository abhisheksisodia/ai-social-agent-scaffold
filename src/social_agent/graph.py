from langgraph.graph import StateGraph, END

from .state import AgentState
from .graphs.research import research_node, approval_gate_1
from .graphs.editorial import editorial_node, approval_gate_2, approval_gate_3
from .graphs.ops import ops_node, approval_gate_4, publish_node
from .graphs.performance import performance_node, approval_gate_5


def build_graph() -> StateGraph:
    g = StateGraph(AgentState)

    g.add_node("research", research_node)
    g.add_node("gate_1", approval_gate_1)
    g.add_node("editorial", editorial_node)
    g.add_node("gate_2", approval_gate_2)
    g.add_node("gate_3", approval_gate_3)
    g.add_node("ops", ops_node)
    g.add_node("gate_4", approval_gate_4)
    g.add_node("publish", publish_node)
    g.add_node("performance", performance_node)
    g.add_node("gate_5", approval_gate_5)

    g.set_entry_point("research")
    g.add_edge("research",   "gate_1")
    g.add_edge("gate_1",     "editorial")
    g.add_edge("editorial",  "gate_2")
    g.add_edge("gate_2",     "gate_3")
    g.add_edge("gate_3",     "ops")
    g.add_edge("ops",        "gate_4")
    g.add_edge("gate_4",     "publish")
    g.add_edge("publish",    "performance")
    g.add_edge("performance","gate_5")
    g.add_edge("gate_5",     END)

    return g.compile()
