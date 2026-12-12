"""Lab 10. Pause for a choice before accepting a local plan."""

from pathlib import Path

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END

from planner.chains import fixture
from planner.graphs import draft, thread
from planner.review import Plan, apply_choices, build_review, is_waiting


def follow_up(state: Plan) -> str:
    # TODO: Send an edit through lookup before another review.
    return END


def experiment(case: str, live: bool, manual: bool) -> dict[str, str]:
    data = fixture(__file__, case)
    graph = build_review(InMemorySaver(), follow_up)
    config = thread("learner")
    graph.invoke({"course": data["course"], "completed": data["completed"]}, config=config)
    pause = graph.get_state(config)
    if not is_waiting(pause):
        return {"Course": data["course"], "Decision": pause.values["decision"],
                "Reviews": "0", "Error": "No eligible plan to review."}
    result, count = apply_choices(graph, config, data["choices"], manual)
    status = result["decision"]
    out = {
        "Paused on": pause.interrupts[0].value["course"],
        "Choices": "Typed by you" if manual else "Scripted rehearsal",
        "History": " → ".join(result["history"]),
        "Responses": str(count),
        "Decision": status,
        "Approved plan": result["course"] if status == "approved" else "none",
    }
    if status in ("approved", "rejected"):
        if manual:
            return out  # The canned chat fixture only matches the scripted example.
        facts = f"Review record {result['history']}. Decision {status}."
        out["Draft"] = draft(live, data["reply"], "Explain the final review outcome, including any change.", facts)
    else:
        out["Error"] = {
            "edited": "The edit skipped its recheck. Route edits back to lookup.",
            "blocked": f"The edit requires {result['missing']}. No plan approved.",
            "unknown": "The edited course is outside the catalog.",
            "waiting": "Review limit reached. No plan approved.",
            "invalid": "Use approve, reject or edit CODE. No plan approved.",
        }[status]
    return out


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    return experiment(case, live, manual=False)
