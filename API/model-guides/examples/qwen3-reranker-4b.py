import getpass
import json
import os
from http.client import HTTPSConnection

question = "How can I reach the gateway from home?"
documents = [
    "Use Git to track source code changes.",
    "Connect to the SIU VPN to use the gateway off campus.",
    "A database index speeds up a search.",
]
payload = {
    "model": "Qwen3-Reranker-4B",
    "query": question,
    "documents": documents,
    "top_n": 2,
}

key = (os.getenv("SIU_AI_KEY") or getpass.getpass("SIU AI key: ")).strip()
if not key:
    raise SystemExit("An SIU AI key is required.")

conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
try:
    conn.request("POST", "/v1/rerank", json.dumps(payload), {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    })
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"HTTP {response.status} for {payload['model']}")
    result = json.load(response)
finally:
    conn.close()

for match in result["results"]:
    i = match["index"]
    score = match["relevance_score"]
    print(f"Document {i}: {score:.6f}  {documents[i]}")
