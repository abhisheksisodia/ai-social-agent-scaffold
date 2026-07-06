from src.social_agent.graphs.research import research_node, approval_gate_1


def test_research_node_returns_posts_and_topics(base_state):
    result = research_node(base_state)
    assert len(result["competitor_posts"]) > 0
    assert len(result["trending_topics"]) > 0
    assert result["trend_brief"].startswith("Market: UK")


def test_research_node_populates_messages(base_state):
    result = research_node(base_state)
    assert any("Research complete" in m for m in result["messages"])


def test_approval_gate_1_auto_approves_in_stub_mode(base_state):
    state_with_brief = {**base_state, "trend_brief": "Some trend brief"}
    result = approval_gate_1(state_with_brief)
    assert result["approvals"]["trend_brief"] is True


def test_research_graph_end_to_end(base_state):
    """Run the full research sub-graph and verify output shape."""
    from src.social_agent.graphs.research import build_research_graph
    g = build_research_graph()
    result = g.invoke(base_state)
    assert result["trend_brief"] != ""
    assert result["approvals"].get("trend_brief") is True
