"""Lab 06. Search a fictional catalog, rerank a shortlist and quote evidence."""

import json
import math
from pathlib import Path

from langchain_core.runnables import RunnableLambda

from planner import gateway
from planner.chains import CatalogLoader, fixture


DATA = Path(__file__).with_name("data")


def cosine(left, right):
    if not left or len(left) != len(right):
        raise ValueError("Vector dimensions do not match.")
    a, b = math.hypot(*left), math.hypot(*right)
    if not a or not b or not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("A vector has no usable direction.")
    return sum((x / a) * (y / b) for x, y in zip(left, right))


def record(doc):
    return f"{doc.metadata['course']} | {doc.metadata['title']}\n{doc.page_content}"


def retrieve(documents, data, online):
    if online:
        instruction = "Instruct: Retrieve courses that answer a student question.\nQuery: "
        vectors = gateway.embeddings([instruction + data["question"], *map(record, documents)])
    else:
        toy = json.loads((DATA / "vectors.json").read_text(encoding="utf-8"))
        vectors = [data["query"], *(toy[d.metadata["course"]] for d in documents)]
    if len(vectors) != len(documents) + 1:
        raise ValueError("Expected one query vector and one vector per course.")
    scores = [(doc, cosine(vectors[0], vector)) for doc, vector in zip(documents, vectors[1:])]
    return sorted(scores, key=lambda pair: -pair[1])[:3]


def reorder(shortlist, ranking):
    """Positions refer to the shortlist. Reject an incomplete or unsafe mapping."""
    positions = [index for index, _ in ranking]
    if (any(type(i) is not int for i in positions)
            or sorted(positions) != list(range(len(shortlist)))
            or any(not math.isfinite(score) for _, score in ranking)):
        raise ValueError("Invalid shortlist positions or scores. No citation issued.")
    # TODO: Read the returned positions to select documents in the new order.
    return [document for document, _ in shortlist]


def run(case: str, live: bool, work: Path) -> dict[str, str]:
    data = fixture(__file__, case)
    online = live and case != "error"
    documents = CatalogLoader(DATA / "catalog.md").load()
    search = RunnableLambda(lambda docs: retrieve(docs, data, online))
    shortlist = search.invoke(documents)
    ranking = gateway.rerank(data["question"], [record(d) for d, _ in shortlist]) if online else data["ranking"]
    result = {
        "Question": data["question"],
        "Models": "SIU embeddings and reranker" if online else "Toy vectors and fixture ranks",
        "Shortlist": ", ".join(f"{d.metadata['course']} ({s:.3f})" for d, s in shortlist),
        "Positions": ", ".join(str(i) for i, _ in ranking),
    }
    try:
        ordered = reorder(shortlist, ranking)
    except ValueError as exc:
        return {**result, "Error": str(exc)}
    best = ordered[0]
    code = best.metadata["course"]
    result.update({
        "Reranked": ", ".join(d.metadata["course"] for d in ordered),
        "Citation": f"[{code}] {best.metadata['source']}",
        "Quote": best.page_content.splitlines()[0],
        "Target": "Match" if code == data["expected"] else "Review",
    })
    return result
