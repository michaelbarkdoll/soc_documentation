"""Check extractive answers against the cited text and the question's label."""

import json
import re
from pathlib import Path

from runner import load_lab

DATA = Path(__file__).resolve().parent / "data" / "answers.json"


def supported(quotation, paragraph):
    """Our extractive contract requires the entire first sentence verbatim."""
    first, dot, _ = paragraph.partition(". ")
    return quotation == (first + "." if dot else paragraph)


def inspect(row, passages, check=supported):
    """Credit text support and question relevance separately."""
    reply = row["answer"].strip()
    target = row["reference"]
    refused = reply == "NONE"
    expected_refusal = target == "NONE"
    parsed = re.fullmatch(r"(.+) \[([A-Z][1-9][0-9]*)\]", reply)
    citation = parsed[2] if parsed else ""
    valid = citation in row["candidates"] and citation in passages
    backed = valid and check(parsed[1], passages[citation])
    if expected_refusal:
        correct = refused
    else:
        correct = backed and citation == target
    return {
        "answered": not refused, "unknown": expected_refusal, "valid": valid,
        "backed": backed, "correct": correct,
    }


def fraction(hits, count):
    return f"{hits}/{count}" if count else "No eligible rows"


def evaluate(api, change, check):
    passages = {p["ID"]: p["Text"] for p in load_lab("01").baseline.read_passages()}
    rows = json.loads(DATA.read_text(encoding="utf-8"))
    if api is not None:
        # One new completion replaces all replay outputs in the live report.
        row = next(r for r in rows if r["id"] == ("G4" if change else "G2"))
        evidence = "\n".join(f"[{p}] {passages[p]}" for p in row["candidates"])
        row["answer"] = api.chat(
            "If a passage answers the question, copy its FIRST sentence exactly, "
            "including the period, followed by one space and its ID in square "
            "brackets. Otherwise reply NONE. No other text.\n"
            f'Question: {row["question"]}\nPassages:\n{evidence}',
            system="Answer only from the given passages.", max_tokens=1024,
        )
        rows = [row]
    elif change:
        rows[1]["answer"] = rows[1]["answer"].replace("4,096", "131,072")

    records = {r["id"]: inspect(r, passages, check) for r in rows}
    answers = [s for s in records.values() if s["answered"]]
    unknowns = [s for s in records.values() if s["unknown"]]
    errors = [key for key, score in records.items() if not score["correct"]]
    return {
        "Correct overall": fraction(len(rows) - len(errors), len(rows)),
        "Valid citations": fraction(sum(s["valid"] for s in answers), len(answers)),
        "Supported quotes": fraction(sum(s["backed"] for s in answers), len(answers)),
        "Correct refusals": fraction(sum(s["correct"] for s in unknowns), len(unknowns)),
        "Unnecessary refusals": sum(not s["answered"] and not s["unknown"]
                                      for s in records.values()),
        "Failed IDs": ", ".join(errors) or "None",
        "Cases checked": ", ".join(records),
    }


def run(api=None, change=False):
    return evaluate(api, change, supported)
