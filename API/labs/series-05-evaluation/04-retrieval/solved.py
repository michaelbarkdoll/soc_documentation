"""Compare ordered candidates on identical answerable questions."""

import json
from pathlib import Path

from gateway import GatewayError
from runner import load_lab

DATA = Path(__file__).resolve().parent / "data" / "rankings.json"


def reciprocal_rank(order, target):
    """The first position is 1. A missing target contributes zero."""
    if target not in order:
        return 0.0
    return 1 / (order.index(target) + 1)


def reorder(shortlist, indices):
    if not shortlist or len(set(shortlist)) != len(shortlist):
        raise ValueError("Expected distinct candidate IDs.")
    if (any(type(i) is not int for i in indices)
            or sorted(indices) != list(range(len(shortlist)))):
        raise ValueError("Rerank all shortlist positions exactly once.")
    return [shortlist[i] for i in indices]


def metrics(rows, k, score=reciprocal_rank):
    eligible = [row for row in rows if row["target"] != "NONE"]
    if not eligible:
        raise ValueError("Need at least one answerable question.")
    if type(k) is not int or k < 1 or any(k > len(r["before"]) for r in eligible):
        raise ValueError("Choose k from 1 through the size of the shortest list.")
    before = [r["before"] for r in eligible]
    after = [reorder(r["before"], r["indices"]) for r in eligible]
    summary = {}
    for stage, lists in [("Before", before), ("After", after)]:
        hits = sum(r["target"] in order[:k] for r, order in zip(eligible, lists))
        rr = [score(order, r["target"]) for r, order in zip(eligible, lists)]
        summary[stage] = {
            "hits": f"{hits}/{len(eligible)}",
            "mrr": round(sum(rr) / len(rr), 4),
        }
    return summary


def evaluate(api, change, score):
    rows = json.loads(DATA.read_text(encoding="utf-8"))
    if api is not None:
        # Preserve original retrieval instructions and query formatting.
        lab = load_lab("01").baseline
        item = rows[0]
        question = item["question"]
        try:
            candidates = lab.retrieve(api, question, lab.read_passages())
            ranked = lab.reorder(api, question, candidates)
        except ValueError:
            raise GatewayError("Check embedding lengths and reranker indices.") from None
        if len(ranked) != len(candidates):
            raise GatewayError("Reranking omitted at least one candidate.")
        item["before"] = [p["ID"] for p in candidates]
        item["indices"] = [item["before"].index(p["ID"]) for p in ranked]
        rows = [item]

    k = 2 if change else 1
    result = metrics(rows, k, score)
    first = rows[0]
    after = reorder(first["before"], first["indices"])
    return {
        f"Before recall@{k}": result["Before"]["hits"],
        f"After recall@{k}": result["After"]["hits"],
        "MRR at four before / after": f'{result["Before"]["mrr"]:.4f} / {result["After"]["mrr"]:.4f}',
        "Unknowns excluded": sum(r["target"] == "NONE" for r in rows),
        "R1 target": first["target"],
        "R1 before": " ".join(first["before"]),
        "R1 after": " ".join(after),
    }


def run(api=None, change=False):
    return evaluate(api, change, reciprocal_rank)
