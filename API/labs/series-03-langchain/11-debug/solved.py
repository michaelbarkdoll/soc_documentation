"""Lab 11. Inspect graph updates and distinguish modeled failures."""

from pathlib import Path
from typing_extensions import TypedDict

from langchain_core.tools import ToolException, tool
from langgraph.graph import END, START, StateGraph

from planner.chains import fixture
from planner.graphs import draft, evaluate


class Trace(TypedDict, total=False):
    course: str
    completed: list[str]
    attempts: int
    status: str
    missing: str


@tool
def probe(course: str, completed: list[str], simulate_timeout: bool) -> dict:
    """Test how a read-only catalog tool handles a simulated timeout."""
    if simulate_timeout:
        raise ToolException("Synthetic timeout")
    status, missing = evaluate(course, completed)
    return {"status": status, "missing": missing}


def route(state: Trace) -> str:
    if state["status"] == "timeout" and state["attempts"] < 2:
        return "lookup"
    return END


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    data = fixture(__file__, case)

    def lookup(state: Trace) -> dict:
        attempt = state["attempts"] + 1
        try:
            update = probe.invoke({
                "course": state["course"], "completed": state["completed"],
                "simulate_timeout": attempt <= data["timeouts"],
            })
        except ToolException:
            # Only the controlled simulation raises this exception.
            update = {"status": "timeout", "missing": "unverified"}
        return {**update, "attempts": attempt}

    builder = StateGraph(Trace)
    builder.add_node("lookup", lookup)
    builder.add_edge(START, "lookup")
    builder.add_conditional_edges("lookup", route, ["lookup", END])
    graph = builder.compile()
    start = {"course": data["course"], "completed": data["completed"], "attempts": 0}
    events = []
    # Keep a local trace of just the attempt number and the result.
    for update in graph.stream(start, config={"recursion_limit": 5}, stream_mode="updates"):
        row = update["lookup"]
        events.append(f"{row['attempts']} {row['status']}")
    out = {
        "Course": data["course"],
        "Simulated timeouts": str(data["timeouts"]),
        "Trace": " → ".join(events),
        "Attempts": str(len(events)),
        "Final status": row["status"],
        "Missing": row["missing"],
    }
    if row["status"] == "timeout":
        out["Error"] = "Lookup unavailable. Leave eligibility unverified."
    else:
        facts = f"Course {data['course']}. Tool trace {events}. Missing {row['missing']}."
        out["Draft"] = draft(live, data["reply"], "Explain the trace and suggest one next step.", facts)
    return out
