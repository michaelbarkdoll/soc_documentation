"""Fictional, local plan review. No enrollment action exists in this project."""

from operator import add
from typing import Annotated, Literal
from typing_extensions import TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt
from pydantic import BaseModel, ConfigDict, ValidationError, model_validator

from planner.graphs import evaluate


class Plan(TypedDict, total=False):
    course: str
    completed: list[str]
    decision: str
    missing: str
    history: Annotated[list[str], add]


class Choice(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    action: Literal["approve", "edit", "reject"]
    course: str | None = None

    @model_validator(mode="after")
    def check_replacement(self):
        if self.action == "edit":
            if not self.course or not self.course.strip():
                raise ValueError("An edit needs a course code.")
        elif self.course is not None:
            raise ValueError("Only edits include a course code.")
        return self


def lookup(state: Plan) -> dict:
    course = state["course"]
    decision, missing = evaluate(course, state["completed"])
    return {"decision": decision, "missing": missing, "history": [f"{course} {decision}"]}


def review(state: Plan) -> dict:
    # LangGraph restarts this node on resume. Keep all work before interrupt pure.
    course = state["course"]
    answer = interrupt({"course": course, "decision": state["decision"],
                        "options": ["approve", "edit", "reject"]})
    try:
        choice = Choice.model_validate(answer)
    except ValidationError:
        return {"decision": "invalid", "history": ["invalid response"]}
    if choice.action == "edit":
        replacement = choice.course.strip().upper()
        return {"course": replacement, "decision": "edited", "missing": "unverified",
                "history": [f"edit {replacement}"]}
    decision = "approved" if choice.action == "approve" else "rejected"
    return {"decision": decision, "history": [decision]}


def after_review(state: Plan) -> str:
    return "lookup" if state["decision"] == "edited" else END


def build_review(saver, route=after_review):
    builder = StateGraph(Plan)
    builder.add_node("lookup", lookup)
    builder.add_node("review", review)
    builder.add_edge(START, "lookup")
    builder.add_conditional_edges(
        "lookup", lambda state: "review" if state["decision"] == "eligible" else END,
        ["review", END],
    )
    builder.add_conditional_edges("review", route, ["lookup", END])
    return builder.compile(checkpointer=saver)


def is_waiting(snapshot) -> bool:
    return snapshot.next == ("review",) and bool(snapshot.interrupts)


def read_choice(course: str) -> dict:
    """Ask a real learner, using only this fictional course code."""
    print(f"Review {course}. No enrollment will occur.")
    try:
        answer = input("Type approve, reject or edit CODE (for example edit CS210): ")
    except EOFError:
        return {"action": "invalid"}
    fields = answer.strip().split()
    if len(fields) == 1:
        return {"action": fields[0].lower()}
    if len(fields) == 2:
        return {"action": fields[0].lower(), "course": fields[1].upper()}
    return {"action": "invalid"}


def apply_choices(graph, config: dict, script: list[dict], manual: bool) -> tuple[dict, int]:
    """Accept at most two answers. A replacement always needs another review."""
    count = 0
    snapshot = graph.get_state(config)
    while is_waiting(snapshot) and count < 2:
        if manual:
            answer = read_choice(snapshot.interrupts[0].value["course"])
        elif count < len(script):
            answer = script[count]
        else:
            break
        graph.invoke(Command(resume=answer), config=config)
        count += 1
        snapshot = graph.get_state(config)
    final = dict(snapshot.values)
    if is_waiting(snapshot):
        final["decision"] = "waiting"
    return final, count
