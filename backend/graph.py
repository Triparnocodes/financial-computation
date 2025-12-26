from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END


class FinanceState(TypedDict):
    balance: float
    rate: float
    year: int
    max_years: int
    interest: float
    logs: List[dict]


def percentage_agent(state: FinanceState) -> FinanceState:
    state["interest"] = (state["rate"] / 100) * state["balance"]
    return state


def arithmetic_agent(state: FinanceState) -> FinanceState:
    state["balance"] += state["interest"]
    return state


def audit_agent(state: FinanceState) -> FinanceState:
    if state["balance"] < 0:
        raise ValueError("Audit failed: negative balance")

    state["logs"].append({
        "year": state["year"],
        "balance": state["balance"]
    })
    return state


def increment_year(state: FinanceState) -> FinanceState:
    state["year"] += 1
    return state


def should_continue(state: FinanceState):
    if state["year"] > state["max_years"]:
        return END
    return "percentage"


def build_graph():
    graph = StateGraph(FinanceState)

    graph.add_node("percentage", percentage_agent)
    graph.add_node("arithmetic", arithmetic_agent)
    graph.add_node("audit", audit_agent)
    graph.add_node("increment", increment_year)

    graph.add_edge(START, "percentage")
    graph.add_edge("percentage", "arithmetic")
    graph.add_edge("arithmetic", "audit")
    graph.add_edge("audit", "increment")

    graph.add_conditional_edges("increment", should_continue)

    return graph.compile()
