"""Lab 12. Restore two threads and review only the paused plan."""

from pathlib import Path
from tempfile import TemporaryDirectory

from langgraph.checkpoint.sqlite import SqliteSaver

from planner.chains import fixture
from planner.graphs import draft, thread
from planner.restart import write_sessions
from planner.review import apply_choices, build_review


def can_resume(snapshot) -> bool:
    # TODO: Require the pending review node and a saved interrupt.
    return False


def experiment(case: str, live: bool, work: Path, manual: bool) -> dict[str, str]:
    data = fixture(__file__, case)
    with TemporaryDirectory(dir=work) as temp:
        db = Path(temp) / "review.sqlite"
        write_sessions(db, "12", data["records"])
        with SqliteSaver.from_conn_string(str(db)) as saver:
            graph = build_review(saver)
            first = graph.get_state(thread("A"))
            second = graph.get_state(thread("B"))
            config = thread(data["resume"])
            selected = graph.get_state(config)
            out = {
                "Restart": "Writer exited. SQLite reopened.",
                "A before review": " → ".join(first.values["history"]),
                "B before review": " → ".join(second.values["history"]),
                "Resume": data["resume"],
                "Choices": "Typed by you" if manual else "Scripted rehearsal",
            }
            if not can_resume(selected):
                out["Approved plan"] = "none"
                out["Error"] = "No permitted review. Check the pending node and interrupt."
                return out
            final, count = apply_choices(graph, config, data["choices"], manual)
            if graph.get_state(thread("B")).values != second.values:
                raise RuntimeError("Session B changed during review of A.")
            out["B after review"] = "unchanged"
            noun = "response" if count == 1 else "responses"
            out["Review"] = f"{count} {noun} → {final['decision']}"
            out["Approved plan"] = final["course"] if final["decision"] == "approved" else "none"

    if final["decision"] == "approved" and not manual:
        facts = f"Local planning history {final['history']}. Missing {final['missing']}."
        out["Draft"] = draft(live, data["reply"], "Contrast the blocked course and approved plan.", facts)
    elif final["decision"] not in ("approved", "rejected"):
        out["Error"] = "Unverified review. No course was approved."
    return out


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    return experiment(case, live, work, manual=False)
