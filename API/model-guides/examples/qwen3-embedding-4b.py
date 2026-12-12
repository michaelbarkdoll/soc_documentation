import getpass
import json
import os
from http.client import HTTPSConnection
from math import sqrt

question = "How can I reach the gateway from home?"
documents = [
    "Use Git to track source code changes.",
    "Connect to the SIU VPN to use the gateway off campus.",
    "A database index speeds up a search.",
]
query = "Instruct: Find passages that answer a student question.\nQuery: " + question
payload = {
    "model": "Qwen3-Embedding-4B",
    "input": [query, *documents],
    "encoding_format": "float",
}

key = (os.getenv("SIU_AI_KEY") or getpass.getpass("SIU AI key: ")).strip()
if not key:
    raise SystemExit("An SIU AI key is required.")

conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
try:
    conn.request("POST", "/v1/embeddings", json.dumps(payload), {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    })
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"HTTP {response.status} for {payload['model']}")
    result = json.load(response)
finally:
    conn.close()

rows = sorted(result["data"], key=lambda row: row["index"])
vectors = [row["embedding"] for row in rows]
print("Vectors:", len(vectors), "Dimensions:", len(vectors[0]))


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sqrt(sum(x * x for x in a))
    norm_b = sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)


matches = [(cosine(vectors[0], v), text)
           for v, text in zip(vectors[1:], documents)]
for score, text in sorted(matches, reverse=True):
    print(f"{score:.3f}  {text}")
