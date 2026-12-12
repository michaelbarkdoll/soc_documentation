"""Audit the original SIU knowledge assistant without editing its behavior."""

import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("original_lab05", HERE / "baseline" / "lab.py")
baseline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(baseline)


def cost(reference, selected):
    """Return classroom risk points for a completed answer or refusal."""
    if selected == reference:
        return 0
    if reference == "NONE":
        return 5
    if selected == "NONE":
        return 1
    return 3


def evaluate(api, change, score):
    dev = json.loads((HERE / "data" / "development.json").read_text(encoding="utf-8"))
    cases = [(query, target) for query, target in baseline.CASES.items()]
    if change:
        cases.extend((row["question"], row["reference"]) for row in dev)

    # One live question uses three routes. Never score an interrupted call as NONE.
    if api is not None:
        cases = [cases[-2] if change else cases[0]]
    reports = [(ref, baseline.run(api, q)) for q, ref in cases]
    pairs = [(ref, report["Selected ID"]) for ref, report in reports]
    hits = sum(ref == picked for ref, picked in pairs)
    points = sum(score(ref, picked) for ref, picked in pairs)
    result = {
        "Answers correct": f"{hits}/{len(pairs)}",
        "Risk points": points,
        "False answers on unknowns": sum(ref == "NONE" and answer != "NONE"
                                         for ref, answer in pairs),
        "Source": "Original live pipeline" if api is not None else "Original offline search",
    }
    if api is not None:
        ref, report = reports[0]
        result["Question"] = "Campus parking" if change else "Home access"
        result["Initial order"] = " ".join(report["Initial order"])
        result["After reranking"] = " ".join(r["ID"] for r in report["Evidence"])
        result["Expected / observed"] = f"{ref} / {report['Selected ID']}"
    else:
        result["Home order"] = " ".join(reports[0][1]["Initial order"])
        result["Original parking"] = pairs[4][1]
        if change:
            for row, (ref, selected) in zip(dev, pairs[5:]):
                result[row["name"]] = f"Expected {ref}, got {selected}"
    return result


def run(api=None, change=False):
    return evaluate(api, change, cost)
