import getpass
import json
import os
from http.client import HTTPSConnection

payload = {
    "model": "Qwen3.8-27B",
    "messages": [{
        "role": "user",
        "content": (
            "What does list(range(2, 9, 3)) return in Python? Give the "
            "list first, then explain the stopping rule in one "
            "sentence."
        ),
    }],
    "max_tokens": 1024,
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
