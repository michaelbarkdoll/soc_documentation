import getpass
import json
import os
from http.client import HTTPSConnection
import base64
from pathlib import Path

path = Path(__file__).with_name("dialog.png")
if not path.is_file():
    raise SystemExit("Save dialog.png beside this script first.")
data = path.read_bytes()
if not data.startswith(b"\x89PNG\r\n\x1a\n"):
    raise SystemExit("Choose a valid PNG file.")
image = base64.b64encode(data).decode("ascii")
payload = {
    "model": "Holo4-27B",
    "messages": [{
        "role": "user",
        "content": [
            {"type": "image_url",
             "image_url": {"url": f"data:image/png;base64,{image}"}},
            {"type": "text",
             "text": "Read the two button labels from left to right. Return just the labels separated by a comma. Do not take any action."}
        ]
    }],
    "max_tokens": 512,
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
