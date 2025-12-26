from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# state declaration
class TestState(TypedDict):
    value: int


#Define the test agent
def double_agent(state: TestState) -> TestState:
    state["value"] = state["value"] * 2
    return state


#build the graph
graph = StateGraph(TestState)

graph.add_node("double", double_agent)

graph.add_edge(START, "double")
graph.add_edge("double", END)

app = graph.compile()


# run the graph
if __name__ == "__main__":
    initial_state: TestState = {"value": 5}

    final_state = app.invoke(initial_state)

    print("Input:", 5)
    print("Output:", final_state["value"])

