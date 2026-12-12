import getpass
import json
import os
from http.client import HTTPSConnection

payload = {
    "model": "D3-Nano",
    "input": "I am off campus. How do I connect to the SIU VPN?",
    "questions": [
        {
            "name": "vpn_help",
            "type": "predicate",
            "instructions": "Is the sender asking for help connecting to a VPN?"
        },
        {
            "name": "topic",
            "type": "choice",
            "instructions": "Which topic best matches this request?",
            "choices": [
                {"value": "printing"},
                {"value": "network"},
                {"value": "library"}
            ]
        }
    ]
}

key = (os.getenv("SIU_AI_KEY") or getpass.getpass("SIU AI key: ")).strip()
if not key:
    raise SystemExit("An SIU AI key is required.")

conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
try:
    conn.request("POST", "/v1/decisions", json.dumps(payload), {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    })
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"HTTP {response.status} for {payload['model']}")
    result = json.load(response)
finally:
    conn.close()

answers = {item["name"]: item for item in result["answers"]}
print("Topic:", answers["topic"]["choice"])
print("VPN question:", round(answers["vpn_help"]["probability"], 3))
