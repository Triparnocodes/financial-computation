from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# define shared state
class Step2State(TypedDict):
    value: float
    percentage: float
    percent_value: float


# percentage agent
def percentage_agent(state: Step2State) -> Step2State:
    """
    Calculates percentage of the given value.
    """
    percent_value = (state["percentage"] / 100) * state["value"]
    state["percent_value"] = percent_value #updated the percent_value state
    return state


# arithmetic agent
def arithmetic_agent(state: Step2State) -> Step2State:
    """
    Adds the percentage value to the base value.
    """
    state["value"] = state["value"] + state["percent_value"]
    return state


# audit agent
def audit_agent(state: Step2State) -> Step2State:
    """
    Validates the intermediate result.
    Stops execution if value is invalid.
    """
    if state["value"] < 0:
        raise ValueError("Audit failed: negative value detected")

    print(f"[AUDIT] Value approved: {state['value']}")
    return state


# build the graph
graph = StateGraph(Step2State)

graph.add_node("percentage", percentage_agent)
graph.add_node("arithmetic", arithmetic_agent)
graph.add_node("audit", audit_agent)

graph.add_edge(START, "percentage")
graph.add_edge("percentage", "arithmetic")
graph.add_edge("arithmetic", "audit")
graph.add_edge("audit", END)

app = graph.compile()

# visualize the graph
if __name__ == "__main__":
    print("\n=== LangGraph Structure (Step 2) ===\n")

    graph_structure = app.get_graph()

    # Print nodes
    print("Nodes:")
    for node in graph_structure.nodes:
        print(f" - {node}")

    # Print edges
    print("\nEdges:")
    for edge in graph_structure.edges:
        print(f" {edge[0]} -> {edge[1]}")

    print("\nMermaid Diagram (can be rendered visually):\n")
    print(graph_structure.draw_mermaid())


# run with user input
if __name__ == "__main__":
    print("=== Step 2: Sequential Agent Orchestration ===")

    value = float(input("Enter initial value: "))
    percentage = float(input("Enter percentage: "))

    initial_state: Step2State = {
        "value": value,
        "percentage": percentage,
        "percent_value": 0.0
    }

    final_state = app.invoke(initial_state)

    print("Final Value:", final_state["value"])
