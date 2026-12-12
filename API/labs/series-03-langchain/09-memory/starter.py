"""Lab 09. Resume a course question after the SQLite writer has exited."""

from pathlib import Path
from tempfile import TemporaryDirectory

from langgraph.checkpoint.sqlite import SqliteSaver

from planner.chains import fixture
from planner.graphs import draft, memory_graph, thread
from planner.restart import write_sessions


def config_for(name: str) -> dict:
    # TODO: The writer stores records as A and B. Use the requested name.
    # Keep thread_id inside configurable.
    return {"configurable": {"thread_id": "new"}}


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    data = fixture(__file__, case)
    with TemporaryDirectory(dir=work) as temp:
        db = Path(temp) / "sessions.sqlite"
        write_sessions(db, "09", data["records"])
        with SqliteSaver.from_conn_string(str(db)) as saver:
            graph = memory_graph(saver)
            config = config_for(data["resume"])
            saved = graph.get_state(config).values
            out = {
                "Restart": "Writer exited. SQLite reopened.",
                "Thread": config["configurable"]["thread_id"],
                "New input": data["course"],
                "Restored": ", ".join(saved.get("completed", [])) or "none",
            }
            if not saved:
                out["Error"] = "No checkpoint for this thread. Use A or B."
                return out
            # The new input deliberately omits completed.
            result = graph.invoke({"course": data["course"]}, config=config)
            other = "B" if data["resume"] == "A" else "A"
            untouched = graph.get_state(thread(other)).values
            out.update({
                "History": " → ".join(result["history"]),
                "Other thread": f"{other} has {len(untouched['history'])} event",
                "Missing": result["missing"],
            })

    facts = (f"{result['course']} is {result['decision']}. "
             f"Completed {result['completed']}. Missing {result['missing']}.")
    out["Draft"] = draft(live, data["reply"], "Summarize the next step for this returning learner.", facts)
    return out
