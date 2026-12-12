"""Lab 07. Read a request, check prerequisites and explain the evidence."""

from operator import add
from pathlib import Path
from typing import Annotated
from typing_extensions import TypedDict

from langgraph.graph import END, START, StateGraph

from planner.chains import fixture
from planner.graphs import draft, evaluate


class Request(TypedDict, total=False):
    course: str
    completed: list[str]
    decision: str
    missing: str
    note: str
    path: Annotated[list[str], add]


def read(state: Request) -> dict:
    return {"course": state["course"].strip().upper(), "path": ["read"]}


def check(state: Request) -> dict:
    decision, missing = evaluate(state["course"], state["completed"])
    return {"decision": decision, "missing": missing, "path": ["check"]}


def connect(builder) -> None:
    builder.add_node("check", check)
    builder.add_edge("read", "check")
    builder.add_edge("check", "explain")


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    data = fixture(__file__, case)

    def explain(state: Request) -> dict:
        if state.get("decision", "unknown") == "unknown":
            return {"path": ["explain"], "note": "No draft. Check the catalog first."}
        facts = (f"Course {state['course']}. Completed {state['completed']}. "
                 f"Decision {state['decision']}. Missing {state['missing']}.")
        note = draft(live, data["reply"], "Explain why the course can or cannot be planned.", facts)
        return {"path": ["explain"], "note": note}

    builder = StateGraph(Request)
    builder.add_node("read", read)
    builder.add_node("explain", explain)
    builder.add_edge(START, "read")
    connect(builder)
    builder.add_edge("explain", END)
    graph = builder.compile()
    result = graph.invoke({"course": data["course"], "completed": data["completed"]})

    decision = result.get("decision", "unchecked")
    out = {
        "Course": result["course"],
        "Completed": ", ".join(result["completed"]) or "none",
        "Node order": " → ".join(result["path"]),
        "Decision": decision,
        "Missing": result.get("missing", "unverified"),
        "Draft": result["note"],
    }
    if decision == "unknown":
        out["Error"] = "Unknown course. Check the catalog ID."
    if decision == "unchecked":
        out["Error"] = "The path skipped check. Connect it before explain."
    return out
