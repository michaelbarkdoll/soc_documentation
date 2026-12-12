import getpass
import json
import os
from http.client import HTTPSConnection

key = (os.getenv("SIU_AI_KEY") or getpass.getpass("SIU AI key: ")).strip()
if not key:
    raise SystemExit("An SIU AI key is required.")

conn = HTTPSConnection("api.cs.siu.edu", timeout=30)
try:
    conn.request("GET", "/v1/models", headers={"Authorization": f"Bearer {key}"})
    response = conn.getresponse()
    if response.status != 200:
        raise SystemExit(f"Model lookup returned HTTP {response.status}")
    for model in json.load(response)["data"]:
        print(model["id"])
finally:
    conn.close()
