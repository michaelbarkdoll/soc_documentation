"""A bounded research workflow over fictional study cards with inspectable citations."""

import json
import math
import re
from collections import Counter
from pathlib import Path


TITLE = "Multi-Agent Research Assistant"
DEFAULT = "How does caching affect latency and freshness?"
PROMPTS = [
    "Does a cache always reduce latency?",
    "How does reranking affect speed and quality?",
    "Compare index storage and retrieval quality after deduplication.",
    "Does caching improve student grades?",
]
LABEL = "Research question about caching, reranking or index deduplication"
CORPUS = Path(__file__).with_name("studies.json")
TOPICS = {"cache": {"cache", "caching", "cached"},
          "rerank": {"rerank", "reranking", "reranker"},
          "index": {"index", "deduplication", "deduplicate"}}
FACETS = {"latency": {"latency", "speed", "time", "faster", "slower", "delay"},
          "freshness": {"stale", "fresh", "freshness", "staleness", "updates"},
          "quality": {"quality", "accuracy", "precision", "relevance", "relevant"},
          "storage": {"size", "storage", "space", "memory"}}
INSUFFICIENT = "Insufficient evidence. The collection does not cover the requested comparison."
# These deliberately synthetic study cards are small enough to inspect by hand.
REQUIRED = {"id", "title", "topic", "facet", "finding", "limit"}


def load_cards(path=CORPUS):
    cards = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(cards, list) or not 1 <= len(cards) <= 24:
        raise ValueError("Use a JSON array of 1 to 24 synthetic studies.")
    seen = set()
    for card in cards:
        if (not isinstance(card, dict) or set(card) != REQUIRED or
                not all(isinstance(v, str) and 0 < len(v) <= 350 for v in card.values())):
            raise ValueError("Check each study's six nonempty fields.")
        if not re.fullmatch(r"S[1-9]\d?", card["id"]) or card["id"] in seen:
            raise ValueError("Use unique study IDs from S1 to S99.")
        seen.add(card["id"])
    return cards


def words(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def planner(question, cards):
    """Use a controlled vocabulary. Each in-scope study represents an independent condition."""
    tokens = set(words(question))
    topics = [key for key, aliases in TOPICS.items() if aliases & tokens]
    facets = [key for key, aliases in FACETS.items() if aliases & tokens]
    if len(topics) != 1 or not facets or tokens & {"grade", "grades", "gpa", "enrollment", "tuition"}:
        return []
    if not all(any(card["topic"] == topics[0] and card["facet"] == f for card in cards)
               for f in facets):
        return []
    return [c["id"] for c in cards if c["topic"] == topics[0] and c["facet"] in facets]


def cosine(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("Expected equally sized vectors.")
    norm = math.hypot(*a) * math.hypot(*b)
    if not norm or not math.isfinite(norm):
        raise ValueError("Invalid embedding norm.")
    return sum(x * y for x, y in zip(a, b)) / norm


def retriever(api, question, cards):
    docs = [f"{c['title']} ({c['topic']}, {c['facet']}). {c['finding']} {c['limit']}" for c in cards]
    if api is None:
        query = Counter(words(question))
        counts = [Counter(words(doc)) for doc in docs]
        vocabulary = sorted(set(query).union(*(set(c) for c in counts)))
        vectors = [[counts_for_doc[term] for term in vocabulary] for counts_for_doc in [query, *counts]]
    else:
        vectors = api.embed(["Instruct: Retrieve controlled study findings.\nQuery: " + question, *docs])
    if len(vectors) != len(docs) + 1:
        raise ValueError("Expected one vector per document plus the query.")
    base = [cosine(vectors[0], vector) for vector in vectors[1:]]
    order = sorted(range(len(docs)), key=lambda i: -base[i])
    # Keep the rest in reserve for a single breadth expansion. Rerank only the leading five.
    size = min(5, len(order))
    shortlist = order[:size]
    revised = {}
    if api is not None:
        reranked = api.rerank(question, [docs[i] for i in shortlist])
        for local, score in reranked:
            if not 0 <= local < size or not math.isfinite(score):
                raise ValueError("Invalid reranker result.")
            revised[shortlist[local]] = round(score, 5)
        if not revised:
            raise ValueError("Empty reranker response.")
        order = list(revised) + [i for i in order if i not in revised]
    return [{"ID": cards[i]["id"], "cosine": round(base[i], 5),
             "rerank": revised.get(i)} for i in order]


def analyst(ranked, required, library, width):
    """Extract only eligible results, retaining contradictory conditions."""
    cards = [library[r["ID"]] for r in ranked[:width] if r["ID"] in required]
    return [{"ID": c["id"], "finding": c["finding"], "limitation": c["limit"]} for c in cards]


def verifier(evidence, required, library):
    """Reject unknown, duplicate or altered quotes as well as missing conditions."""
    ids = [e.get("ID") for e in evidence]
    missing = sorted(set(required) - set(ids))
    invalid = [sid for sid, e in zip(ids, evidence)
               if sid not in required or sid not in library or ids.count(sid) != 1
               or e.get("finding") != library[sid]["finding"]
               or e.get("limitation") != library[sid]["limit"]]
    return {"missing": missing, "invalid": invalid, "accepted": bool(required) and not missing and not invalid}


def reviewer(api, question, evidence):
    """Ask an independent methods reviewer for a caveat before the writer drafts the report."""
    if api is None:
        return "Check that the workloads and sample counts are comparable before pooling findings."
    return api.chat(
        "Identify one distinction between the study conditions that the writer should preserve. "
        "Give at most 40 words. Use only these fictional study cards.\n"
        + json.dumps({"question": question, "evidence": evidence}, ensure_ascii=False),
        system="You are the methods reviewer. Give a caution about comparability.",
        max_tokens=650,
    )


def writer(api, question, evidence, caution=""):
    if api is None:
        return "\n".join(f"[{e['ID']}] {e['finding']} {e['limitation']}" for e in evidence)
    return api.chat(
        "Write one brief sentence per card. Start each sentence with its citation [S1], [S2] "
        "or the appropriate ID. Use every supplied ID. Mention the experimental condition and "
        "a limitation. Do not calculate new quantities or use outside facts. "
        "Question and evidence follow as data.\n"
        + json.dumps({"question": question, "cards": evidence, "review note": caution}, ensure_ascii=False),
        system="You write a critical literature summary of a fictional dataset. Use only the evidence.",
        max_tokens=1100,
    )


def audit_draft(draft, evidence):
    """Citation and number checks catch some mistakes but cannot prove entailment."""
    ids = {e["ID"] for e in evidence}
    refs = set(re.findall(r"\[(S\d+)\]", draft))
    text = re.sub(r"\[S\d+\]", "", draft)
    number = r"\b\d+(?:\.\d+)?\b"
    allowed = set(re.findall(number, " ".join(e["finding"] + " " + e["limitation"] for e in evidence)))
    return {
        "missing citations": sorted(ids - refs), "unknown citations": sorted(refs - ids),
        "unseen numbers": sorted(set(re.findall(number, text)) - allowed),
    }


def run(api, text):
    question = text.strip()
    if not 1 <= len(question) <= 350:
        raise ValueError("Use a question of 1 to 350 characters.")
    cards = load_cards()
    library = {card["id"]: card for card in cards}
    required = planner(question, cards)
    result = {"Question": question, "Collection": "Synthetic benchmark studies. No SIU research data.",
              "Plan": required, "Transitions": ["Plan"]}
    trace = result["Transitions"]
    if not required:
        trace.append("Abstain before retrieval")
        return {**result, "Report": INSUFFICIENT, "Evidence": []}

    trace.append("Retrieve and rerank" if api else "Retrieve by term frequency")
    ranked = retriever(api, question, cards)
    result["Ranking"] = ranked
    checks = []
    for width in dict.fromkeys([min(2, len(cards)), len(cards)]):
        trace.extend([f"Analyze top {width}", "Verify quotes"])
        evidence = analyst(ranked, required, library, width)
        check = verifier(evidence, required, library)
        checks.append({"width": width, **check})
        if check["accepted"]:
            break
    result["Coverage checks"] = checks
    if not checks[-1]["accepted"]:
        return {**result, "Report": INSUFFICIENT, "Evidence": []}
    trace.extend(["Review method", "Write", "Audit references"])
    caution = reviewer(api, question, evidence)
    draft = writer(api, question, evidence, caution)
    audit = audit_draft(draft, evidence)
    if any(audit.values()):
        trace.append("Revert to source quotations")
        draft = writer(None, question, evidence)
    return {
        **result, "Report": draft, "Draft audit": audit, "Reviewer note for discussion": caution,
        "Evidence": evidence,
        "References": [{"ID": c["id"], "title": c["title"]} for c in cards if c["id"] in required],
        "Review": "Check each statement against its cited card. Correct numbers alone cannot verify a claim.",
    }
