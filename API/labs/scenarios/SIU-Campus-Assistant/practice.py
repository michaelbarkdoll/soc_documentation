"""Local question runner. See gateway_lab.py for the Step 5 comparison."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
QUESTION = "Can three of us reserve a study room for three hours?"
DECLINE = "I don't have a source for that question. Please check with library staff."
RULE = "Study rooms require at least two people. Some group rooms have a two-hour daily limit and others have a four-hour daily limit. You can reserve up to two weeks ahead."
LINK = "https://lib.siu.edu/about/policies/group-study-policy.php"

# Expected source IDs are the answer key. None means the assistant must decline.
CASES = [
    (QUESTION, "R1"),
    ("How far ahead can I reserve a study room?", "R1"),
    ("Can I reserve a semester laptop?", "L1"),
    ("How long can I borrow headphones?", "H1"),
    ("Is a study room free right now?", None),
    ("What is the fee for lost headphones?", None),
    ("When does the library close tonight?", None),
    ("Can I borrow headphones and reserve a room?", None),
    ("CAN I RESERVE A SEMESTER LAPTOP", "L1"),
]


def words(question):
    """Ignore case, spacing and a final question mark. Keep word order and numbers."""
    return question.casefold().strip().removesuffix("?").split()


def load_sources():
    try:
        data = json.loads((ROOT / "sources.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        raise SystemExit("Cannot read sources.json. Restore it from the project ZIP.") from None
    if not isinstance(data, list) or not data:
        raise SystemExit("Expected a list of sources in sources.json.")
    for source in data:
        if (not isinstance(source, dict)
                or not all(isinstance(source.get(k), str) for k in ("id", "text", "url"))
                or not isinstance(source.get("active"), bool)
                or not all(isinstance(source.get(k), list)
                           and all(isinstance(s, str) for s in source[k])
                           for k in ("tags", "questions"))):
            raise SystemExit("Check the source fields. Restore sources.json from the ZIP.")
    return data


def score(answer, sources):
    """Compare the full response, including its citation, with the expected source."""
    by_id = {row["id"]: row for row in sources if row["active"]}
    passed = 0
    for question, key in CASES:
        if key is None:
            expected = DECLINE
        else:
            if key not in by_id:
                raise SystemExit(f"Missing active source {key}. Restore sources.json.")
            source = by_id[key]
            expected = f"{source['text']} [{key}]\n{source['url']}"
        result = answer(question, sources)
        if result == expected:
            print("PASS", key or "decline", "|", question)
            passed += 1
        else:
            print("FAIL", key or "decline", "|", question)
            print("Got:", result)
    print(f"{passed} of {len(CASES)} checks passed.")
    return passed == len(CASES)


def run(answer):
    parser = argparse.ArgumentParser(description="Practice with a local library guide.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--ask", metavar="QUESTION", help="Try a question locally.")
    mode.add_argument("--test", action="store_true", help="Run local checks.")
    args = parser.parse_args()
    sources = load_sources()
    if args.test:
        if not score(answer, sources):
            raise SystemExit(1)
    else:
        question = QUESTION if args.ask is None else args.ask
        print("Practice only. R0 is a fictional outdated note.")
        print("Question:", question)
        print(answer(question, sources))
