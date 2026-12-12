"""Counterbalanced repeated measures on a tiny public Qwen4 question bank."""

import ast
import math
import operator
import re
from statistics import mean, median


TITLE = "AI Reasoning Benchmark"
DEFAULT = "search 1"
PROMPTS = ["logic 1", "math 1", "queue 1", "debug 1", "code 1", "search 3", "all 1"]
LABEL = "Task and repetitions, e.g. search 1. Each task costs three live requests per repetition."
LEVELS = ("low", "high", "xhigh")
# The reference answers are used only by the scorer. Do not put them in the prompt.
BANK = {
    "search": (
        "A binary search uses zero-based inclusive bounds [0, 14], floor midpoint, "
        "and array a[i] = 2*i. How many midpoint probes are needed to find 18?", "3"),
    "math": (
        "A job takes 80 seconds on one core. Half the original time is perfectly parallelizable. "
        "On four identical cores with zero overhead, how many seconds does it take?", "50"),
    "logic": (
        "Four jobs A, B, C, D run once in four slots. A precedes B, B precedes D, "
        "and C precedes D. How many valid orders exist?", "3"),
    "queue": (
        "An empty FIFO receives 4, 9, 6 in order. Remove two elements, insert 8, then move "
        "the front element to the back. What is the front value now?", "8"),
    "debug": (
        "A Python loop starts with s=0. For every i in range(2, 10, 3), "
        "it executes s += i. What final value does s have?", "15"),
    "code": (
        "Return a single Python arithmetic expression in n giving the sum of the first n "
        "positive odd integers for nonnegative n. Use only n, integers, parentheses, "
        "addition, subtraction and multiplication. Do not include a function or markdown.", "n*n"),
}
# A deliberately imperfect fixture lets students debug the scorer without spending tokens.
FIXTURE = {"search": "3", "math": "20", "logic": "3", "queue": "8", "debug": "15", "code": "n+n"}
CASES = (0, 1, 2, 3, 7, 21)
OPERATORS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul}


def arithmetic(node, n):
    """Interpret a small arithmetic grammar without executing generated Python."""
    if isinstance(node, ast.Name) and node.id == "n":
        return n
    if isinstance(node, ast.Constant) and type(node.value) is int and abs(node.value) <= 100:
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        result = OPERATORS[type(node.op)](arithmetic(node.left, n), arithmetic(node.right, n))
        if abs(result) <= 1_000_000:
            return result
    raise ValueError("Outside the arithmetic grammar.")


def grade(task, answer):
    value = answer.strip()
    if task != "code":
        correct_format = bool(re.fullmatch(r"(?:0|[1-9][0-9]{0,5})", value))
        return {"format_ok": correct_format, "correct": value == BANK[task][1],
                "checks": int(value == BANK[task][1]), "total": 1}
    try:
        if not 1 <= len(value) <= 80 or not re.fullmatch(r"[n0-9()+* \-]+", value):
            raise ValueError("Bad input.")
        expr = ast.parse(value, mode="eval").body
        passed = sum(arithmetic(expr, n) == n * n for n in CASES)
    except (ValueError, SyntaxError, RecursionError):
        return {"format_ok": False, "correct": False, "checks": 0, "total": len(CASES)}
    return {"format_ok": True, "correct": passed == len(CASES),
            "checks": passed, "total": len(CASES)}


def design(text):
    words = text.lower().split()
    if not 1 <= len(words) <= 2 or words[0] not in (*BANK, "all"):
        raise ValueError("Choose search, math, logic, queue, debug, code or all, followed by 1 to 3.")
    if len(words) == 2 and words[1] not in {"1", "2", "3"}:
        raise ValueError("Use 1, 2 or 3 repetitions.")
    n = int(words[1]) if len(words) == 2 else 1
    tasks = tuple(BANK) if words[0] == "all" else words[:1]
    return tasks, n


def plan(tasks, repeats):
    for trial in range(1, repeats + 1):
        for index, task in enumerate(tasks):
            # At three trials each effort occupies each position once for each task.
            offset = (trial - 1 + index) % len(LEVELS)
            for level in LEVELS[offset:] + LEVELS[:offset]:
                yield task, trial, level


def observe(api, task, trial, effort):
    row = {"task": task, "trial": trial, "effort": effort, "seconds": None, "tokens": None}
    if api is None:
        answer = FIXTURE[task]
        row["status"] = "fixture"
    else:
        prompt = BANK[task][0]
        if task != "code":
            prompt += " Return the answer as a single integer with no other text."
        before = len(api.calls)
        try:
            answer = api.chat(prompt, effort=effort, max_tokens=1024)
        except (RuntimeError, ValueError, OSError) as error:
            # Keep transport failures in the denominator. Never persist error messages or headers.
            row.update(status=type(error).__name__, answer="", format_ok=False, correct=False,
                       checks=0, total=len(CASES) if task == "code" else 1)
            return row
        row["status"] = "reply" if answer and answer.strip() else "empty"
        if len(api.calls) > before:
            meta = api.calls[-1]
            row.update(seconds=meta.get("seconds"), tokens=meta.get("tokens"))
    answer = answer or ""
    row.update(grade(task, answer))
    row["answer"] = answer.strip()[:100]
    return row


def summary(rows):
    results = []
    for level in LEVELS:
        group = [r for r in rows if r["effort"] == level]
        times = [r["seconds"] for r in group if r["seconds"] is not None]
        tokens = [r["tokens"] for r in group if r["tokens"] is not None]
        results.append({
            "effort": level, "attempts": len(group), "correct": sum(r["correct"] for r in group),
            "accuracy_pct": round(100 * mean(r["correct"] for r in group), 1),
            "valid_format": sum(r["format_ok"] for r in group),
            "live_replies": sum(r["status"] == "reply" for r in group),
            "checks_passed": sum(r["checks"] for r in group),
            "checks_total": sum(r["total"] for r in group),
            "mean_s": round(mean(times), 3) if times else None,
            "median_s": round(median(times), 3) if times else None,
            "mean_tokens": round(mean(tokens), 1) if tokens else None,
            "token_observations": len(tokens),
        })
    return results


def paired_results(rows):
    paired = {(r["task"], r["trial"], r["effort"]): r for r in rows}
    results = []
    for level in LEVELS[1:]:
        wins = losses = ties = omitted = 0
        for low in rows:
            if low["effort"] != "low":
                continue
            other = paired[(low["task"], low["trial"], level)]
            if any(row["status"] not in ("reply", "fixture") for row in (low, other)):
                omitted += 1
            elif other["correct"] == low["correct"]:
                ties += 1
            elif other["correct"]:
                wins += 1
            else:
                losses += 1
        # Exact two-sided sign test for discordant pairs. Repeated prompts may be correlated.
        n, k = wins + losses, min(wins, losses)
        p = min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n) if n else None
        results.append({"versus low": level, "wins": wins, "losses": losses, "ties": ties,
                        "incomplete": omitted, "sign_test_p": round(p, 5) if p is not None else None})
    return results


def run(api, text):
    tasks, repeats = design(text)
    rows = []
    for task, trial, effort in plan(tasks, repeats):
        rows.append(observe(api, task, trial, effort))
        if api is not None and len(rows) >= 3 and all(r["status"] != "reply" for r in rows[-3:]):
            raise ValueError("Three consecutive requests returned no usable text. Check access, "
                             "rate limits and the output budget before retrying one task.")
    return {
        "Mode": ("Live Qwen4 responses" if api is not None else
                 "Offline scorer demonstration. Every effort uses the same fixture. No model measured."),
        "Design": f"{len(tasks)} task(s) x {repeats} trial(s) x {len(LEVELS)} efforts",
        "Summary": summary(rows),
        "Paired comparisons": paired_results(rows),
        "Observations": rows,
        "Scoring": "Accuracy counts errors as failures. Pairwise counts exclude missing replies. "
                   "The sign test is illustrative. Repeating one question does not create independent tasks.",
        "Questions": [{"task": t, "prompt": BANK[t][0], "reference": BANK[t][1]} for t in tasks],
    }
