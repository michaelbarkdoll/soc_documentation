"""Student workspace. Grow this graph without changing the safety checks."""
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from recovery import State, run

CHECK_FILE_FIRST = False


def recommend(result):
    return result.get("menu") is True


def after_restore(state):
    return END


def build(nodes):
    graph = StateGraph(State)
    graph.add_node("plan", nodes.plan)
    graph.add_edge(START, "plan")
    graph.add_edge("plan", END)
    return graph.compile(checkpointer=InMemorySaver())


if __name__ == "__main__":
    run(build, recommend, CHECK_FILE_FIRST)
