"""Write two SQLite threads in a short-lived offline Python process."""

import json
import os
from pathlib import Path
import subprocess
import sys

from langgraph.checkpoint.sqlite import SqliteSaver

from planner.graphs import memory_graph, thread
from planner.review import build_review, is_waiting


def write_sessions(database: Path, lab: str, data: dict) -> None:
    """The caller opens the same database only after this function returns."""
    root = Path(__file__).resolve().parents[1]
    env = {key: value for key, value in os.environ.items()
           if key.upper() in {"PATH", "HOME", "SYSTEMROOT", "USERPROFILE",
                              "TEMP", "TMP", "TMPDIR", "LANG", "LC_ALL", "WINDIR"}}
    # The writer sees no gateway credentials, model replies or approval choices.
    subprocess.run(
        [sys.executable, "-B", "-m", "planner.restart", lab, str(database.resolve())],
        input=json.dumps(data), text=True, cwd=root, env=env,
        check=True, timeout=90,
    )


def seed(database: Path, lab: str, data: dict) -> None:
    with SqliteSaver.from_conn_string(str(database)) as saver:
        if lab == "09":
            graph = memory_graph(saver)
            for name in ["A", "B"]:
                graph.invoke({"completed": data[name]}, config=thread(name))
        elif lab == "12":
            graph = build_review(saver)
            # Preserve the first failure in A. Its next request reuses completed.
            graph.invoke({"course": data["blocked"], "completed": data["A"]},
                         config=thread("A"))
            if graph.get_state(thread("A")).values["decision"] != "blocked":
                raise ValueError("Choose a course whose prerequisite A lacks.")
            graph.invoke({"course": data["unknown"], "completed": data["B"]},
                         config=thread("B"))
            if graph.get_state(thread("B")).values["decision"] != "unknown":
                raise ValueError("Choose a course outside the fictional catalog.")
            graph.invoke({"course": data["proposal"]}, config=thread("A"))
            if not is_waiting(graph.get_state(thread("A"))):
                raise ValueError("Choose an eligible proposal for A.")
        else:
            raise ValueError("The checkpoint writer supports Labs 09 and 12.")


if __name__ == "__main__":
    seed(Path(sys.argv[2]), sys.argv[1], json.load(sys.stdin))
