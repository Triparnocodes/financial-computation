from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END


# define the state
class Step3State(TypedDict):
    balance: float
    rate: float
    year: int
    max_years: int
    interest: float
    logs: List[dict]


# percentage agent
def percentage_agent(state: Step3State) -> Step3State:
    """
    Calculates yearly interest.
    """
    state["interest"] = (state["rate"] / 100) * state["balance"]
    return state


# arithmetic agent
def arithmetic_agent(state: Step3State) -> Step3State:
    """
    Adds interest to the balance.
    """
    state["balance"] = state["balance"] + state["interest"]
    return state


# audit agent
def audit_agent(state: Step3State) -> Step3State:
    """
    Validates balance and logs yearly result.
    """
    if state["balance"] < 0:
        raise ValueError(
            f"Audit failed at year {state['year']}: negative balance"
        )

    state["logs"].append({
        "year": state["year"],
        "balance": state["balance"]
    })

    print(
        f"[AUDIT] Year {state['year']} approved → Balance: {state['balance']}"
    )

    return state


# increment year agent
def increment_year(state: Step3State) -> Step3State:
    state["year"] += 1
    return state


# loop condition
def should_continue(state: Step3State):
    if state["year"] > state["max_years"]:
        return END
    return "percentage"


# build the graph
graph = StateGraph(Step3State)

graph.add_node("percentage", percentage_agent)
graph.add_node("arithmetic", arithmetic_agent)
graph.add_node("audit", audit_agent)
graph.add_node("increment", increment_year)

graph.add_edge(START, "percentage")
graph.add_edge("percentage", "arithmetic")
graph.add_edge("arithmetic", "audit")
graph.add_edge("audit", "increment")

graph.add_conditional_edges(
    "increment",
    should_continue
)

app = graph.compile()


# run with user input
if __name__ == "__main__":
    print("=== Step 3: Compound Interest (Year-by-Year) ===")

    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter annual interest rate (%): "))
    years = int(input("Enter number of years: "))

    initial_state: Step3State = {
        "balance": principal,
        "rate": rate,
        "year": 1,
        "max_years": years,
        "interest": 0.0,
        "logs": []
    }

    final_state = app.invoke(initial_state)

    print("\nFinal Balance:", final_state["balance"])
