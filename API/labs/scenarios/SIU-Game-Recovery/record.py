"""Build a LangSmith run tree locally. This exercise never posts a trace."""
import json
from pathlib import Path
from langsmith.run_trees import RunTree

ROOT = Path(__file__).resolve().parent


class Trace:
    def __init__(self, case, rule, mode):
        self.root = RunTree(name="Firefly Relay", run_type="chain",
                            inputs={"case": case, "rule": rule, "mode": mode})

    def log(self, kind, name, inputs, outputs):
        # Only these deliberately constructed activity records enter the tree.
        step = self.root.create_child(name=name, run_type=kind, inputs=inputs)
        step.end(outputs=outputs)
        parts = [f"{field}={value}" if field in ("recommendation", "verified") else str(value)
                 for field, value in outputs.items()]
        print(name, "|", " | ".join(parts), flush=True)

    def finish(self, outcome):
        self.root.end(outputs={"result": outcome})
        return {
            "trace_id": str(self.root.id),
            "scenario": self.root.inputs,
            "steps": [
                {"name": r.name, "kind": r.run_type, "inputs": r.inputs, "outputs": r.outputs}
                for r in self.root.child_runs
            ],
            "result": outcome,
        }


def save(record, root=ROOT):
    folder = root / "runs"
    folder.mkdir(exist_ok=True)
    for n in range(1, 1000):
        path = folder / f"run-{n:03}.json"
        try:
            with path.open("x", encoding="utf-8") as stream:
                json.dump(record, stream, indent=2, ensure_ascii=False)
        except FileExistsError:
            continue
        print("Local LangSmith trace:", path.relative_to(root).as_posix())
        return path
    raise SystemExit("Archive your earlier runs first.")
