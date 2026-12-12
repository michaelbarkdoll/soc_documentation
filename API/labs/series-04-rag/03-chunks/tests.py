"""Run with python tests.py or python tests.py --student from this lab."""
import json
import math
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent


def check(mode="solved"):
    rule = runpy.run_path(str(HERE / (mode + ".py")))["rule"]
    cases = json.loads((HERE / "data" / "cases.json").read_text(encoding="utf-8"))
    for i, case in enumerate(cases, 1):
        expected = case["expected"]
        try:
            actual = rule(*case["inputs"])
        except ValueError:
            if expected == "ValueError":
                continue
            raise
        if expected == "ValueError" or (isinstance(expected, bool) and type(actual) is not bool):
            raise AssertionError(f"Check case {i} in data/cases.json")
        if isinstance(expected, float):
            assert math.isclose(actual, expected, abs_tol=1e-9), f"Check case {i}"
        else:
            assert expected == actual, f"Check case {i} in data/cases.json"
    return len(cases)


if __name__ == "__main__":
    print(check("starter" if "--student" in sys.argv else "solved"), "rule cases passed")
