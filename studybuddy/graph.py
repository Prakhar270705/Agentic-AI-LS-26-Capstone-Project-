from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from agents import research_agent, fallback_research_agent, quiz_agent


class State(TypedDict):
    topic: str
    notes: str
    quiz: str
    answers: str
    feedback: str
    retries: int


def route_after_research(state):
    if state["notes"]:
        return "quiz_agent"
    if state["retries"] < 2:
        return "research_agent"
    return "fallback_research_agent"


def build_graph():
    graph = StateGraph(State)

    graph.add_node("research_agent", research_agent)
    graph.add_node("fallback_research_agent", fallback_research_agent)
    graph.add_node("quiz_agent", quiz_agent)

    graph.add_edge(START, "research_agent")
    graph.add_conditional_edges(
        "research_agent",
        route_after_research,
        {
            "research_agent": "research_agent",
            "quiz_agent": "quiz_agent",
            "fallback_research_agent": "fallback_research_agent",
        },
    )
    graph.add_edge("fallback_research_agent", "quiz_agent")
    graph.add_edge("quiz_agent", END)

    return graph.compile()
