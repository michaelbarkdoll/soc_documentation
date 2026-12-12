"""Only live runs use SIU. The browser never receives a key."""
import math
import os
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
import httpx

BASE = "https://api.cs.siu.edu/v1"
MODEL = "Qwen4-35B-A3B-128K"
VECTOR = "Qwen3-Embedding-4B"
RANK = "Qwen3-Reranker-4B"


def credential():
    key = os.environ.get("SIU_AI_KEY", "").strip()
    if not key or not key.isascii() or not key.isprintable() or " " in key:
        raise ValueError("A private SIU_AI_KEY is required")
    return key


def chat():
    """The SIU quickstart, with low effort and no automatic retries."""
    return ChatOpenAI(
        base_url=BASE, api_key=credential(), model=MODEL,
        use_responses_api=False, reasoning_effort="low", temperature=0.2,
        max_retries=0, timeout=100, max_tokens=1600,
        http_client=httpx.Client(follow_redirects=False, timeout=100),
    )


def post(path, data=None):
    method = "GET" if data is None else "POST"
    response = httpx.request(method, BASE + path, json=data, timeout=100,
                             headers={"Authorization": "Bearer " + credential()})
    response.raise_for_status()
    return response.json()


def discover():
    names = {item["id"] for item in post("/models")["data"]}
    return {name: name in names for name in (MODEL, VECTOR, RANK)}


def embeddings(texts: list[str]) -> list[list[float]]:
    # Send plain text in one request. The gateway handles Qwen tokenization.
    encoder = OpenAIEmbeddings(
        model=VECTOR, base_url=BASE, api_key=credential(), timeout=100,
        max_retries=0, check_embedding_ctx_length=False,
        http_client=httpx.Client(follow_redirects=False, timeout=100),
        model_kwargs={"encoding_format": "float"},
    )
    vectors = encoder.embed_documents(texts)
    if (len(vectors) != len(texts) or not vectors or not vectors[0]
            or any(len(v) != len(vectors[0]) or not all(map(math.isfinite, v)) for v in vectors)):
        raise ValueError("Incomplete embedding response")
    return vectors


def rerank(query: str, texts: list[str]) -> list[tuple[int, float]]:
    rows = post("/rerank", {"query": query, "documents": texts,
                            "top_n": len(texts), "model": RANK})["results"]
    pairs = [(r["index"], float(r["relevance_score"])) for r in rows]
    if (sorted(i for i, _ in pairs) != list(range(len(texts)))
            or any(not math.isfinite(s) for _, s in pairs)):
        raise ValueError("Invalid reranker response")
    return sorted(pairs, key=lambda pair: -pair[1])
