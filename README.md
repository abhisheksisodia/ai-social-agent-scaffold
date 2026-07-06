# AI Social Media Research Agent — Scaffold

Generic agent scaffold for social media competitor research, content brief generation, scheduling, and performance tracking. Built with LangGraph, FastAPI, and Slack Bolt.

## Architecture

Four LangGraph sub-graphs connected by five Slack approval gates:

```
[Research Graph]    — competitor discovery, trend analysis
      ↓ gate 1: trend brief approved
[Editorial Graph]   — content brief, draft captions, visual concepts
      ↓ gate 2: content brief approved
      ↓ gate 3: draft captions approved
[Ops Graph]         — scheduling, platform coordination
      ↓ gate 4: schedule approved
[Performance Graph] — analytics, engagement tracking, optimization
      ↓ gate 5: report reviewed
```

## Stack

- **Python 3.11+**
- **LangGraph** — orchestration (multi-graph, checkpointed state)
- **FastAPI** — REST API + Slack action webhook
- **Slack Bolt** — Socket Mode entrypoint + approval gates
- **PostgreSQL** — state persistence via `langgraph-checkpoint-postgres`
- **Tavily** — web/social search (stub available for local dev)

## Quick Start

```bash
# 1. Copy env file
cp .env.example .env
# Edit .env — set ANTHROPIC_API_KEY at minimum. USE_STUBS=true by default.

# 2. Start Postgres
make db-up

# 3. Install
make install

# 4. Run tests
make test

# 5. Start server
make dev
# → http://localhost:8080
```

## Stub Mode

Set `USE_STUBS=true` and `STUB_APPROVE_ALL=true` in `.env` (default) to run the full pipeline with zero external API calls. Every tool returns realistic fixture data. This lets you develop and test the entire agent graph before any credentials are provisioned.

## Project Structure

```
src/social_agent/
├── main.py              # FastAPI app entry point
├── graph.py             # Top-level LangGraph wiring
├── state.py             # Shared AgentState TypedDict
├── graphs/
│   ├── research.py      # Competitor + trend discovery
│   ├── editorial.py     # Content creation
│   ├── ops.py           # Scheduling + publishing
│   └── performance.py   # Analytics + optimization
├── tools/
│   ├── scraper.py       # BrightData/Tavily stub
│   ├── casper.py        # Casper webhook stub
│   ├── editorial_api.py # Editorial Pipeline API stub
│   ├── sprout.py        # Sprout Social stub
│   └── publishing.py    # ManyChat/scheduling stub
├── slack/
│   ├── bot.py           # Slack Bolt app
│   └── gates.py         # 5 approval gate handlers
└── db/
    ├── models.py        # SQLAlchemy models
    └── session.py       # DB session factory
tests/
scripts/
    seed_mock_data.py    # Populate DB with fixture data
```

## Tasks (for Mohammad)

Work through these in order before OT access arrives:

| # | Task | Done when |
|---|------|-----------|
| 1 | Scaffold repo structure | `make install && make test` passes (0 tests, no errors) |
| 2 | Implement all 5 tool stubs | `USE_STUBS=true` — all tools return mock data, zero API calls |
| 3 | Wire research graph + first test | `make test` runs 1 passing test, research sub-graph end-to-end |
