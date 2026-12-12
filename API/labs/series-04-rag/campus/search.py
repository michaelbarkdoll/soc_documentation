"""Vector preparation, local Chroma persistence and transparent ranking."""
import math
import os
import re
from contextlib import contextmanager
from .handbook import digest, read
from .siu import EMBED, INSTRUCTION

# Set these before importing Chroma. Both create and reopen explicitly disable
# Chroma's default embedding function. Queries always supply numbers directly.
os.environ["ANONYMIZED_TELEMETRY"] = "FALSE"
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"


def vectors(gateway, documents, questions, *, heldout=False):
    """Share repeated inputs within one request. Never send labels or answer keys."""
    queries = [INSTRUCTION + q["question"] for q in questions]
    texts = list(dict.fromkeys([*documents, *queries]))
    if gateway:
        values = gateway.vectors(texts)
    else:
        # Recorded Qwen3 vectors are keyed by input digest. A changed string gets
        # no fabricated similarity. Choose Live to embed newly written text.
        fixture = read("vectors.json")["vectors"]
        if heldout:
            fixture.update(read("heldout-vectors.json")["vectors"])
        try:
            values = [fixture[digest(t)] for t in texts]
        except KeyError:
            raise ValueError("Unknown input. Restore the fixture or embed new text in Live.") from None
    return dict(zip(texts, values, strict=True))


def cosine(x, y):
    if not x or len(x) != len(y) or not math.hypot(*x) or not math.hypot(*y):
        raise ValueError("Cosine needs two nonzero vectors of equal length.")
    return sum(a*b for a, b in zip(x, y)) / (math.hypot(*x) * math.hypot(*y))


@contextmanager
def local_db(path):
    import chromadb
    from chromadb.config import Settings
    path.mkdir(parents=True, exist_ok=True)
    settings = Settings(anonymized_telemetry=False, allow_reset=False)
    with chromadb.PersistentClient(path=str(path.resolve()), settings=settings) as client:
        yield client


def open_collection(client, name):
    collection = client.get_collection(name, embedding_function=None)
    if (collection.metadata or {}).get("owner") != "siu-juniper-v1":
        raise ValueError("Use a separate lab work directory.")
    return collection


def build(client, name, records, vec, revision):
    """Create a fresh controlled experiment. Never reset a whole Chroma store."""
    if name in {c.name for c in client.list_collections()}:
        open_collection(client, name)  # Check ownership before replacing this collection.
        client.delete_collection(name)
    width = len(next(iter(vec.values())))
    c = client.create_collection(
        name, embedding_function=None, configuration={"hnsw": {"space": "cosine"}},
        metadata={"model": EMBED, "dimensions": width, "revision": revision,
                  "owner": "siu-juniper-v1"})
    store(c, records, vec)
    return c


def store(collection, records, vec):
    if not records:
        return
    texts = [r["text"] for r in records.values()]
    metadata = [{k: v for k, v in r.items() if k not in ("text", "id")}
                for r in records.values()]
    collection.upsert(ids=list(records), documents=texts, metadatas=metadata,
                      embeddings=[vec[text] for text in texts])


def signature(collection):
    meta = collection.metadata
    return meta["model"], meta["dimensions"], meta["revision"]


def permits(role):
    if role == "staff":
        return ["public", "staff"]
    if role == "student":
        return ["public"]
    return []


def where(role, rule=None):
    allowed = permits(role)
    if rule is not None and rule(role) != allowed:
        raise ValueError("Role rule disagrees with the trusted access policy.")
    if not allowed:
        raise PermissionError("Unknown role. No retrieval allowed.")
    return {"access": {"$in": allowed}}


def terms(text):
    stop = set("a an the i in at for to of are what do from can where where's how does is".split())
    return set(re.findall(r"[a-z0-9]+", text.casefold())) - stop


def fusion(keyword_rank, dense_rank):
    return 1 / (60 + keyword_rank) + 1 / (60 + dense_rank)


def search(collection, query, vec, records, role, *, policy=None, score=None):
    """Filter *both* candidate sets at the database. No unauthorized post-filter."""
    filters = where(role, policy)
    eligible = collection.get(where=filters, include=["documents", "metadatas"])
    if not eligible["ids"]:
        return []
    # Stable tie breaking uses the manifest order, never a label from the test set.
    eligible_ids = set(eligible["ids"])
    ids = [key for key in records if key in eligible_ids]
    if len(ids) != len(eligible_ids):
        raise ValueError("Unexpected or stale source in the index.")
    for key, text, meta in zip(eligible["ids"], eligible["documents"], eligible["metadatas"]):
        if (records[key]["access"] not in permits(role)
                or meta["sha256"] != digest(text) or meta["sha256"] != records[key]["sha256"]):
            raise ValueError("Metadata or passage mismatch. Rebuild the index.")
    # In this tiny benchmark rank every authorized item, so every item has both ranks.
    dense = collection.query(query_embeddings=[vec[INSTRUCTION + query]], where=filters,
                             n_results=len(ids), include=["distances"])
    if set(dense["ids"][0]) != eligible_ids:
        raise ValueError("Dense and keyword candidates disagree.")
    cos = dict(zip(dense["ids"][0], (1 - d for d in dense["distances"][0])))
    hits = {key: len(terms(query) & terms(records[key]["text"])) for key in ids}
    keyword = sorted(ids, key=lambda i: -hits[i])
    semantic = sorted(ids, key=lambda i: -cos[i])
    rows = []
    for key in ids:
        kr, dr = keyword.index(key) + 1, semantic.index(key) + 1
        blend = (score or fusion)(kr, dr)
        if not math.isclose(blend, fusion(kr, dr)):
            raise ValueError("Check the two 1-based ranks and rank constant 60.")
        rows.append({**records[key], "hits": hits[key], "cosine": round(cos[key], 5),
                     "keyword_rank": kr, "dense_rank": dr, "fusion": blend})
    rows.sort(key=lambda r: (-r["fusion"], r["dense_rank"]))
    for rank, row in enumerate(rows, start=1):
        row["hybrid_rank"] = rank
    return rows


def rerank(gate, query, candidates, mapping=None, *, heldout=False):
    """Reranker positions belong to this shortlist, not the source corpus."""
    ids = [r["id"] for r in candidates]
    if gate:
        order = gate.reorder(query, [r["text"] for r in candidates])
    else:
        # Offline scores are recorded in input-ID space, not array-position space.
        filename = "heldout-rerank.json" if heldout else "rerank.json"
        scores = read(filename).get(digest(query), {})
        if any(key not in scores for key in ids):
            raise ValueError("No reranking fixture for this input. Use Live.")
        order = sorted(enumerate(scores[key] for key in ids), key=lambda pair: -pair[1])
    rows = []
    for rank, (position, value) in enumerate(order, start=1):
        key = mapping(position, ids) if mapping else ids[position]
        if key != ids[position]:
            raise ValueError("Map each reranker index back to the exact shortlist.")
        rows.append({**candidates[position], "position": position,
                     "rerank": round(value, 6), "final_rank": rank})
    return rows
