"""Two repeated blocks. Keep matched trials separate from availability."""
import json
from pathlib import Path
from statistics import median

from gateway import GatewayError
from runner import load_lab

DATA = Path(__file__).resolve().parent / "data"
LEVELS = ("low", "high", "xhigh")


def paired(rows):
    """Keep all three settings of a block only if all three returned."""
    groups = {}
    for row in rows:
        block = groups.setdefault(row["block"], {})
        level = row["effort"]
        if level not in LEVELS or level in block:
            raise ValueError("Expected each supported level once per block.")
        block[level] = row
    kept = []
    for group in groups.values():
        if len(group) == len(LEVELS) and not any(r.get("error") for r in group.values()):
            kept.extend(group[level] for level in LEVELS)
    return kept


def live(api, questions):
    refs = load_lab("01").baseline.read_passages()
    sources = {p["ID"]: p["Text"] for p in refs if p["ID"] in ("A1", "A2")}
    tasks = {q["id"]: q["question"] for q in questions}
    prompt = ("Answer each question using only the passages. Return a JSON object "
              "mapping each question ID to a passage ID or NONE when unsupported. "
              "No markdown.\nPassages: " + json.dumps(sources) + "\nQuestions: "
              + json.dumps(tasks))
    rows = []
    for block, ordering in enumerate([LEVELS, LEVELS[::-1]], start=1):
        for effort in ordering:
            row = {"block": block, "effort": effort}
            try:
                raw = api.chat(prompt, effort=effort, max_tokens=2048)
            except GatewayError:
                row["error"] = "gateway"
            else:
                row.update(tokens=api.calls[-1]["tokens"], seconds=api.calls[-1]["seconds"])
                row["reply"] = load_lab("06").parse(raw, questions)
            rows.append(row)
    return rows


def summarize(rows, questions, score=paired):
    kept = score(rows)
    result = {
        "Paired blocks": f"{len(kept) // 3}/2",
        "API errors": sum(bool(r.get("error")) for r in rows),
        "Responses": f"{sum('reply' in r for r in rows)}/6",
    }
    for effort in LEVELS:
        trials = [r for r in kept if r["effort"] == effort]
        if not trials:
            result[effort] = "No paired observations"
            continue
        hits = sum(r["reply"].get(q["id"]) == q["reference"]
                   for r in trials for q in questions)
        tokens = [r["tokens"] for r in trials]
        total = sum(tokens) if None not in tokens else "n/a"
        latency = median(r["seconds"] for r in trials)
        result[effort] = (f"{hits}/{len(trials) * len(questions)} | "
                          f"{total} tokens | {latency:.2f} s")
    result["Columns"] = "Hits | total tokens | median time"
    return result


def run(api=None, change=False, score=paired):
    questions = json.loads((DATA / "questions.json").read_text(encoding="utf-8"))
    if api is None:
        rows = json.loads((DATA / "trials.json").read_text(encoding="utf-8"))
        if change:
            rows[3] = {"block": 2, "effort": "xhigh", "error": "simulated timeout"}
    else:
        if change:
            raise ValueError("The simulated timeout is available only in replay.")
        rows = live(api, questions)
    report = summarize(rows, questions, score)
    report["Source"] = "Qwen4 live" if api is not None else "Synthetic replay"
    return report
