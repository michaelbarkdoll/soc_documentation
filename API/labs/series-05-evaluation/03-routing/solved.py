"""Score independent JSON, number and route checks on synthetic or live answers."""

import json
from pathlib import Path

from gateway import GatewayError
from runner import load_lab

DATA = Path(__file__).resolve().parent / "data" / "cases.json"
ROUTES = ("network", "limits", "models", "outside")


def status_ok(value, expected):
    """Accept exactly null for missing evidence or the correct integer code."""
    if expected is None:
        return value is None
    return type(value) is int and value == expected


def reject_constant(_name):
    raise ValueError("Non-JSON constant")


def grade(text, expected, check=status_ok):
    """Return syntax, response contract and grounded claim as independent checks."""
    try:
        # Retain every pair, so repeating a key cannot hide an earlier answer.
        pairs = json.loads(text, object_pairs_hook=tuple, parse_constant=reject_constant)
    except (ValueError, TypeError):
        return False, False, False
    if type(pairs) is not tuple or len(pairs) != 1 or pairs[0][0] != "status":
        return True, False, False
    value = pairs[0][1]
    contract = value is None or (type(value) is int and 100 <= value <= 599)
    return True, contract, contract and check(value, expected)


def request_route(api, question):
    payload = {
        "input": question,
        "questions": [{
            "name": "topic", "type": "choice",
            "instructions": (
                "Classify the SIU request. network means VPN or remote access, "
                "limits means request budget or traffic, models means model "
                "settings, and outside means unrelated to the AI gateway."
            ),
            "choices": [{"value": value} for value in ROUTES],
        }],
    }
    response = api.decide(payload)
    answers = response.get("answers") if isinstance(response, dict) else None
    if not isinstance(answers, list):
        raise GatewayError("D3-Nano response lacks an answers list.")
    matches = [a for a in answers if isinstance(a, dict) and a.get("name") == "topic"]
    if len(matches) != 1 or matches[0].get("type") != "choice":
        raise GatewayError("D3-Nano did not return one topic choice.")
    choice = matches[0].get("choice")
    if choice not in ROUTES:
        raise GatewayError("D3-Nano did not return a route from the supplied choices.")
    return choice


def fraction(hits, count):
    return f"{hits}/{count}" if count else "No eligible rows"


def evaluate(api, change, check):
    rows = json.loads(DATA.read_text(encoding="utf-8"))
    focus = next(row for row in rows if row["id"] == "Q4")
    if api is not None:
        focus = next(row for row in rows if row["id"] == ("Q4" if change else "Q1"))
        rows = [focus]
        passages = load_lab("01").baseline.read_passages()
        source = next(p["Text"] for p in passages if p["ID"] == focus["passage"])
        focus["decision"] = request_route(api, focus["question"])
        focus["reply"] = api.chat(
            'Return only a JSON object with one key "status". Use the HTTP '
            'status integer supported by the passage, or null if absent.\n'
            f'Question: {focus["question"]}\nPassage: {source}', max_tokens=768,
        )
    elif change:
        focus["reply"] = '{"status":400}'

    completed = [row for row in rows if "api_error" not in row]
    scores = [grade(row["reply"], row["status"], check) for row in completed]
    numbers = [s for row, s in zip(completed, scores) if row["status"] is not None]
    routes = sum(row["decision"] == row["route"] for row in rows)
    return {
        "Valid JSON": fraction(sum(s[0] for s in scores), len(completed)),
        "Correct codes": fraction(sum(s[2] for s in numbers), len(numbers)),
        "Correct routes": fraction(routes, len(rows)),
        "Status contract": fraction(sum(s[1] for s in scores), len(completed)),
        "All claims incl. null": fraction(sum(s[2] for s in scores), len(completed)),
        "Chat API failures": len(rows) - len(completed),
        "Focus": f'{focus["id"]} expects {focus["status"]} and {focus["route"]}',
        "Observed route": focus["decision"],
    }


def run(api=None, change=False):
    return evaluate(api, change, status_ok)
