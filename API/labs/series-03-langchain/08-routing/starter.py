"""Lab 08. Ask for a missing course code and stop with a bounded budget."""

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
    attempts: int
    question: str
    path: Annotated[list[str], add]
    decision: str
    missing: str


def route(state: Request) -> str:
    # TODO: Check a supplied code first, including a code on the final try.
    # Ask again only when the code is empty and fewer than two tries are used.
    if state["attempts"] >= 1:
        return "stop"
    return "check" if state["course"] else "ask"


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    data = fixture(__file__, case)

    def inspect(state: Request) -> dict:
        return {"course": state["course"].strip().upper(), "path": ["inspect"]}

    def clarify(state: Request) -> dict:
        # Generate the question once. The second attempt reuses it.
        question = state.get("question") or draft(
            live, data["question"], "Ask one short question requesting the missing course code.",
            "A learner asks which prerequisite applies. The course code is missing.",
        )
        i = state["attempts"]
        reply = data["replies"][i] if i < len(data["replies"]) else ""
        return {"question": question, "course": reply, "attempts": i + 1,
                "path": ["ask"]}

    def check(state: Request) -> dict:
        decision, missing = evaluate(state["course"], state["completed"])
        return {"decision": decision, "missing": missing, "path": ["check"]}

    builder = StateGraph(Request)
    builder.add_node("inspect", inspect)
    builder.add_node("ask", clarify)
    builder.add_node("check", check)
    builder.add_node("stop", lambda _: {"decision": "unresolved", "path": ["stop"]})
    builder.add_edge(START, "inspect")
    builder.add_conditional_edges("inspect", route, ["ask", "check", "stop"])
    builder.add_edge("ask", "inspect")
    builder.add_edge("check", END)
    builder.add_edge("stop", END)
    state = builder.compile().invoke(
        {"course": data["course"], "completed": data["completed"], "attempts": 0},
        config={"recursion_limit": 10},
    )
    out = {
        "Initial code": data["course"] or "blank",
        "Question": state.get("question", "Not needed"),
        "Replies": " / ".join(x.strip() or "blank" for x in data["replies"][:state["attempts"]]) or "none",
        "Attempts": str(state["attempts"]),
        "Route": " → ".join(state["path"]),
        "Decision": state["decision"],
        "Missing": state.get("missing", "unverified"),
    }
    if state["decision"] == "unresolved":
        out["Error"] = "No course code within the attempt limit. Start a new request."
    if state["decision"] == "unknown":
        out["Error"] = "The supplied course code is outside the catalog."
    return out
