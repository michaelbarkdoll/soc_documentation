import getpass
import json
import os
from http.client import HTTPSConnection

payload = {
    "model": "Qwen3.8-27B-64K",
    "messages": [{
        "role": "user",
        "content": (
            "Compare the two notes. Report only changes to room and "
            "starting time. Cite A and B for each change.\nA: The "
            "practice lab meets Tuesday at 2 PM in room 101. Bring a "
            "laptop.\nB: The practice lab meets Tuesday at 3 PM in room "
            "205. Bring a laptop."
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
