"""Edit compare. Run from the series folder with python runner.py 06 --starter."""
from runner import load_lab


def compare(reviews, verdicts):
    """Count exact matches and file each other ID under one error type.

    A vote outside PASS and FAIL, including a missing key, belongs in invalid.
    A false pass accepts an answer the reference rejects. Preserve input order.
    """
    out = {"match": 0, "false_pass": [], "false_fail": [], "invalid": []}
    # TODO: Loop over reviews and compare each verdict with its human label.
    # This first draft counts only passes. What about agreed rejections?
    out["match"] = sum(r["human"] == verdicts.get(r["id"]) == "PASS" for r in reviews)
    return out


def run(api=None, change=False):
    return load_lab("06").run(api, change, score=compare)
