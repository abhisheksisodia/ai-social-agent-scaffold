from typing import TypedDict, Annotated, Sequence
import operator


class AgentState(TypedDict):
    # Inputs
    market: str                        # e.g. "UK", "US"
    campaign_brief: str

    # Research outputs
    competitor_posts: list[dict]
    trending_topics: list[str]
    trend_brief: str

    # Editorial outputs
    content_brief: str
    draft_captions: list[str]
    visual_concepts: list[str]

    # Ops outputs
    schedule: list[dict]
    publish_results: list[dict]

    # Performance outputs
    analytics_report: str

    # Approval gate state — merged across all gate nodes
    approvals: Annotated[dict, operator.or_]

    # Conversation/event log
    messages: Annotated[Sequence[str], operator.add]
