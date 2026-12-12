"""Paired, one-shot audit against a frozen policy and unseen question families."""
import hashlib
import json
from math import sqrt
from pathlib import Path

from runner import load_lab

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"


def verify_freeze(root=HERE.parent):
    """Normalize platform line endings before checking the frozen bytes."""
    manifest = json.loads((DATA / "freeze.json").read_text(encoding="utf-8"))
    for path, expected in manifest.items():
        content = (root / path).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(content).hexdigest() != expected:
            raise ValueError("Frozen material changed. Restore the original series files.")


def interval(hits, total):
    """Approximate 95% Wilson score interval for a single proportion."""
    if total == 0:
        return None
    p, z = hits / total, 1.96
    scale = 1 + z**2 / total
    center = (p + z**2 / (2 * total)) / scale
    half = z * sqrt((p * (1 - p) + z**2 / (4 * total)) / total) / scale
    return max(0, center - half), min(1, center + half)


def summary(rows):
    valid = [r for r in rows if not r.get("error")]
    mistakes = [r["id"] for r in valid if r["selected"] != r["reference"]]
    return len(valid) - len(mistakes), len(valid), mistakes


def assess(api=None, change=False):
    verify_freeze()
    gate = load_lab("09")
    versions = gate.read("versions.json")
    cases = json.loads((DATA / "held-out.json").read_text(encoding="utf-8"))
    a = gate.evaluate(cases, versions["A"], api)
    b = gate.evaluate(cases, versions["B"], api)
    if change:
        # A deliberately missing row tests how fragile the apparent gain is.
        if api is not None:
            raise ValueError("Simulate a missing row only in replay.")
        target = next(r for r in b if r["id"] == "H7")
        del target["selected"]
        target["error"] = "simulated missing result"
    return a, b


def run(api=None, change=False, score=interval):
    a, b = assess(api, change)
    gate = load_lab("09")
    passed, _, bad, failures = gate.decide(b, gate.read("policy.json"))
    ha, na, wrong_a = summary(a)
    hb, nb, wrong_b = summary(b)
    observed = [r["id"] for r in b if not r.get("error")]
    wins = sum(k in wrong_a and k not in wrong_b for k in observed)
    losses = sum(k not in wrong_a and k in wrong_b for k in observed)
    limits = score(hb, nb)
    spread = f"{limits[0]:.1%} to {limits[1]:.1%}" if limits else "no evidence"
    unknown = sum(r["reference"] == "NONE" and not r.get("error") for r in b)
    return {
        "Decision for B": "GATE PASS" if passed else "HOLD",
        "A then B hits": f"{ha}/{na} then {hb}/{nb}",
        "B 95% interval": spread,
        "B failed refusals": f"{bad}/{unknown}",
        "B missing results": f"{failures}/{len(b)}",
        "A then B mistakes": (", ".join(wrong_a) or "none") + " to " + (", ".join(wrong_b) or "none"),
        "Wins / losses / ties": f"{wins} / {losses} / {len(observed) - wins - losses}",
        "Source": "Qwen4 prompt pair" if api is not None else "Frozen local selectors",
    }
