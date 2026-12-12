"""Lab 03. Rank a small fictional campus corpus and inspect retrieval errors."""

from collections import Counter
from math import fsum, isfinite, log, sqrt
from pathlib import Path
import json
import re

TITLE = "Semantic search engine"
LABEL = "Search the fictional campus handbook"
DEFAULT = "How do I use university resources from home?"
GOLD = {
    DEFAULT: "vpn",
    "How can I get a paper copy of my assignment?": "print",
    "Can I keep a borrowed textbook longer?": "books",
    "Where can three classmates book a room for tomorrow?": "center",
    "How do I recover an old version of my program?": "git",
}
PROMPTS = list(GOLD)[1:]
STOP = set("a an and are as at be before can do for from how i if in is it my of on "
           "or the then to use when where whether with you your".split())
# A transparent offline control, hand-crafted for this corpus. These related
# words illustrate how dimension choice affects similarity. No neural model
# runs locally, and the control cannot measure SIU embedding quality.
CONCEPTS = {
    "remote": "home off-campus vpn tunnel remote encrypted apartment",
    "printing": "paper kiosk release queue print printer pages copy",
    "reading": "borrowed textbook loan renewed renew library longer",
    "group": "room rooms reserve meeting classmates study",
    "history": "git earlier history old version revision program restore recover code",
}


def ingest(path=None):
    """Use one paragraph per chunk and preserve both document and chunk IDs."""
    file = Path(path) if path else Path(__file__).with_name("corpus.json")
    records = json.loads(file.read_text(encoding="utf-8-sig"))
    chunks, seen = [], set()
    for doc in records:
        key = doc["id"]
        if not key or key in seen or not isinstance(doc["paragraphs"], list):
            raise ValueError("Each document needs a unique ID and a list of paragraphs.")
        seen.add(key)
        for index, body in enumerate(doc["paragraphs"], 1):
            if body.strip():
                chunks.append({"id": f"{key}.{index}", "document": key,
                               "title": doc["title"], "text": body.strip()})
    if not chunks:
        raise ValueError("Add at least one nonempty paragraph to the corpus.")
    return chunks


def terms(text):
    return [t for t in re.findall(r"[a-z]+(?:-[a-z]+)?", text.lower()) if t not in STOP]


def tfidf(queries, documents):
    """Fit inverse document frequencies on the chunks, never the questions."""
    counts = [Counter(terms(text)) for text in documents]
    frequency = Counter(term for row in counts for term in row)
    weights = {t: log((1 + len(documents)) / (1 + n)) + 1
               for t, n in sorted(frequency.items())}
    rows = [Counter(terms(q)) for q in queries] + counts
    return [[row[t] * w for t, w in weights.items()] for row in rows]


def concept_vectors(texts):
    vocab = [set(words.split()) for words in CONCEPTS.values()]
    return [[len(set(terms(text)) & group) for group in vocab] for text in texts]


def cosine(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("Vectors must have the same positive dimension.")
    length = sqrt(fsum(x * x for x in a)) * sqrt(fsum(y * y for y in b))
    return fsum(x * y for x, y in zip(a, b)) / length if length else 0.0


def rank(chunks, query, vectors, require_overlap):
    if len(chunks) != len(vectors):
        raise ValueError("The vector count does not match the chunk count.")
    ranked = [(cosine(query, vec), chunk) for vec, chunk in zip(vectors, chunks)]
    if require_overlap:
        ranked = [(score, item) for score, item in ranked if score > 0]
    return sorted(ranked, key=lambda pair: (-pair[0], pair[1]["id"]))


def rank_of(ranking, document):
    return next((n for n, (_, chunk) in enumerate(ranking, 1)
                 if chunk["document"] == document), None)


def summarize(ranking):
    return [{"Rank": n, "Chunk": chunk["id"], "Score": round(score, 4),
             "Source": chunk["title"], "Passage": chunk["text"]}
            for n, (score, chunk) in enumerate(ranking[:3], 1)]


def run(api, text):
    query = text.strip() or DEFAULT
    if len(query) > 400:
        raise ValueError("Use a search question up to 400 characters long.")
    chunks = ingest()
    questions = list(dict.fromkeys([query, *GOLD]))
    qcount = len(questions)
    documents = [c["text"] for c in chunks]
    lexical = tfidf(questions, documents)
    if api is None:
        name = "Hand-built concepts"
        other = concept_vectors(questions + documents)
    else:
        name = "Qwen3-Embedding-4B"
        inputs = [f"Instruct: Find passages that answer a student question.\nQuery: {q}"
                  for q in questions] + documents
        other = api.embed(inputs)
        if (len(other) != len(inputs) or not other[0]
                or any(len(v) != len(other[0]) or not all(isfinite(x) for x in v) for v in other)):
            raise ValueError("Check the returned embedding count, dimensions and values.")
    methods = {"TF-IDF": lexical, name: other}
    rankings = {
        key: {q: rank(chunks, matrix[i], matrix[qcount:], api is None or key == "TF-IDF")
              for i, q in enumerate(questions)}
        for key, matrix in methods.items()
    }
    audit, metrics = [], []
    for q, target in GOLD.items():
        row = {"Question": q, "Target": target}
        for method in methods:
            row[method] = rank_of(rankings[method][q], target) or "Miss"
        audit.append(row)
    for method in methods:
        positions = [row[method] for row in audit]
        mrr = sum(1 / p for p in positions if p != "Miss") / len(positions)
        metrics.append({"Method": method, "First place": f"{positions.count(1)}/{len(GOLD)}",
                        "Mean reciprocal rank": round(mrr, 3)})
    return {
        "Question": query,
        "Corpus": f"{len(chunks)} paragraph chunks",
        "Vector dimensions": [{"Method": k, "Dimensions": len(v[0])} for k, v in methods.items()],
        "Keyword results": summarize(rankings["TF-IDF"][query]) or "No term overlap.",
        name + " results": summarize(rankings[name][query]) or "No matching concept.",
        "First relevant chunk positions": audit,
        "Five labeled questions": metrics,
        "Interpretation": ("The offline concepts are hand-built. Use live mode for real embeddings."
                           if api is None else
                           "Scores compare chunks within each method. A high rank alone cannot prove relevance."),
    }
