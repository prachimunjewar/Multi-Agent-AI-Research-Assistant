from typing import TypedDict
from langgraph.graph import StateGraph, END

from nodes import (
    search_agent,
    summarize_agent,
    factcheck_agent,
    report_agent
)

class ResearchState(TypedDict):

    query: str

    search_results: list

    summary: str

    factcheck: str

    final_report: str


builder = StateGraph(ResearchState)

builder.add_node(
    "search",
    search_agent
)

builder.add_node(
    "summarize",
    summarize_agent
)

builder.add_node(
    "factcheck",
    factcheck_agent
)

builder.add_node(
    "report",
    report_agent
)

builder.set_entry_point("search")

builder.add_edge(
    "search",
    "summarize"
)

builder.add_edge(
    "summarize",
    "factcheck"
)

builder.add_edge(
    "factcheck",
    "report"
)

builder.add_edge(
    "report",
    END
)

graph = builder.compile()