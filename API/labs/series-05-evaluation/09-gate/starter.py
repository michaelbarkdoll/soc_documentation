"""An average can hide a serious error. Implement every condition."""
from runner import load_lab


def decide(rows, policy):
    """Return (passed, hits, bad, errors). Use the policy file without changing it.

    Count API errors separately. A selected ID must match the reference for
    a hit. A reference of NONE requires NONE. Compare accuracy using raw counts.
    """
    # TODO: Exclude transport failures from accuracy, then check all five limits.
    # This draft checks average accuracy alone. A parking error can slip through.
    hits = sum(row.get("selected") == row.get("reference") for row in rows)
    return bool(rows) and hits / len(rows) >= policy["accuracy_floor"], hits, 0, 0


def run(api=None, change=False):
    return load_lab("09").run(api, change, score=decide)
