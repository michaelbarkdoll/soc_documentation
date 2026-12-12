import getpass
import json
import os
from http.client import HTTPSConnection

payload = {
    "model": "Qwen4-35B-A3B-128K",
    "messages": [{
        "role": "user",
        "content": (
            "Using zero-based indexing, binary search [3, 7, 11, 15, "
            "19, 23, 27] for 23. Give the midpoint indices visited in "
            "order and the final index. Use at most two sentences."
        ),
    }],
    "max_tokens": 1024,
    "reasoning_effort": "low",
}

key = (os.getenv("SIU_AI_KEY") or getpass.getpass("SIU AI key: ")).strip()
if not key:
    raise SystemExit("An SIU AI key is required.")

conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
try:
    conn.request("POST", "/v1/chat/completions", json.dumps(payload), {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    })
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"HTTP {response.status} for {payload['model']}")
    result = json.load(response)
finally:
    conn.close()

answer = result["choices"][0]
print((answer["message"]["content"] or "").strip())
if answer["finish_reason"] == "length":
    print("The reply hit the token limit.")
