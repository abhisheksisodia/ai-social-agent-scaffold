# Scaffold Guide

This guide explains the architecture decisions behind the scaffold and walks through
the patterns you need to extend it. Read this before writing your first node or tool.

---

## Architecture Overview

The agent runs as a 4-stage LangGraph pipeline. Each stage is a sub-graph with its own
node functions and tool set. Human approval gates (Slack) sit between stages.

```
[Research Graph]
    ↓ (approval gate 1: trend brief approved)
[Editorial Graph]
    ↓ (approval gate 2: content brief approved)
    ↓ (approval gate 3: draft captions approved)
[Ops Graph]
    ↓ (approval gate 4: schedule approved)
[Performance Graph]
    ↓ (approval gate 5: report reviewed)
```

Each sub-graph is independently compilable and testable. The top-level `graph.py`
wires them together into the full pipeline.

---

## Stub Pattern

Every external integration starts as a stub that returns realistic fixture data.
This lets the full pipeline run locally before any credentials are provisioned.

The pattern is consistent across all 5 tool files:

```python
import os
from langchain_core.tools import tool

USE_STUBS = os.getenv("USE_STUBS", "true").lower() == "true"

STUB_DATA = [...]   # realistic fixture — same shape as the real API response

@tool
def my_tool(arg: str) -> list[dict]:
    """Tool docstring — used by LangGraph as the tool description."""
    if USE_STUBS:
        return STUB_DATA
    # Real implementation goes here once credentials are provisioned
    raise NotImplementedError("Credentials not yet provisioned")
```

Set `USE_STUBS=true` in `.env` (the default) to run everything with zero external calls.
Swap in the real implementation one tool at a time as credentials arrive.

---

## Approval Gate Pattern

Each gate uses LangGraph's `interrupt()` to pause execution and wait for a human decision.
Resumption happens via a Slack action callback hitting the FastAPI `/slack/actions` endpoint.

```python
from langgraph.types import interrupt

def approval_gate_1(state: AgentState) -> dict:
    """Pause and request Slack approval for the trend brief."""
    approved = interrupt({
        "gate": "trend_brief_approval",
        "message": f"Trend brief ready:\n\n{state['trend_brief']}\n\nApprove?",
    })
    return {"approvals": {"trend_brief": approved}}
```

For local development without Slack, set `STUB_APPROVE_ALL=true` (the default):

```python
STUB_APPROVE_ALL = os.getenv("STUB_APPROVE_ALL", "true").lower() == "true"

def approval_gate_1(state: AgentState) -> dict:
    if STUB_APPROVE_ALL:
        return {"approvals": {"trend_brief": True}}
    # real interrupt logic above
```

The FastAPI `/slack/actions` endpoint resumes a paused thread:

```python
@app.post("/slack/actions")
async def slack_action(payload: dict):
    thread_id = payload["thread_id"]
    gate      = payload["gate"]
    approved  = payload["action"] == "approve"
    config = {"configurable": {"thread_id": thread_id}}
    graph.invoke({"approvals": {gate: approved}}, config=config)
    return {"status": "resumed"}
```

---

## State Design

All sub-graphs share a single `AgentState` TypedDict. Each stage reads what it needs
and appends its outputs — nothing is mutated in place.

Key patterns:
- `Annotated[dict, operator.or_]` on `approvals` — gate results merge rather than overwrite
- `Annotated[Sequence[str], operator.add]` on `messages` — log entries accumulate across all stages
- All other fields are plain types — each stage sets them once and downstream stages read them

---

## Adding a New Sub-Graph

1. Create `src/social_agent/graphs/<name>.py`
2. Define a node function: `def <name>_node(state: AgentState) -> dict`
3. Define a gate function: `def approval_gate_N(state: AgentState) -> dict`
4. Wire into a `StateGraph` via `build_<name>_graph() -> StateGraph`
5. Register the node and gate in `graph.py`
6. Add a test in `tests/test_<name>.py` following the pattern in `test_research.py`

---

## Adding a New Tool

1. Create `src/social_agent/tools/<name>.py`
2. Add stub data constant: `STUB_<NAME> = [...]`
3. Implement the tool with the `@tool` decorator and `USE_STUBS` guard
4. Import and call it from the relevant graph node

---

## Your First 3 Tasks

The scaffold already includes working implementations. Work through these to understand
the patterns before extending:

| # | Task | Done when |
|---|------|-----------|
| 1 | Read the existing research graph end-to-end | You can explain what each function does and why |
| 2 | Add a test for the editorial graph | `make test` runs with the new test passing |
| 3 | Implement the full pipeline test | `make test` runs a test that invokes `build_graph()` end-to-end with stub state |

---

## Replacing Stubs with Real Implementations

When credentials for an external API are provisioned:

1. Open the relevant tool file (e.g. `src/social_agent/tools/scraper.py`)
2. Replace the `raise NotImplementedError(...)` line with the real API call
3. Keep the `USE_STUBS` guard — useful for running tests without hitting live APIs
4. Add an integration test that calls the real API (skip in CI with `pytest.mark.integration`)

The stub and real implementation coexist in the same file — no refactoring needed when
credentials arrive, just fill in the gap.

---

## Extending to a Real Platform

When porting this scaffold to a production environment:

- Replace `DATABASE_URL` with a connection string pointing to your managed PostgreSQL
- Add Slack bot/app tokens and set a real `SLACK_CHANNEL_ID`
- Set `USE_STUBS=false` and `STUB_APPROVE_ALL=false`
- Add real API credentials to the environment (never commit them)
- Wire `LangGraph`'s `PostgresStore` checkpointer in `main.py` for durable state across restarts
- Register the service with your infrastructure's service discovery and secrets management systems
