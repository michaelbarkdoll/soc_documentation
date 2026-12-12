"""Fixed SIU inference routes. No redirects, transcripts, keys on disk or training calls."""
import getpass
import json
import os
import re
import sys
import warnings
from http.client import HTTPSConnection, HTTPException

CHAT = "Qwen4-35B-A3B-128K"
DECIDE = "D3-Nano"
LABELS = ["access", "network", "printing"]
RULE = "Classify each ticket by primary issue. access = credentials, account or sign-in. network = Wi-Fi, cable or internet connectivity. printing = printers, output, paper or queues."


class Gateway:
    def __init__(self):
        key = os.environ.get("SIU_AI_KEY", "").strip()
        if not key and sys.stdin.isatty():
            with warnings.catch_warnings():
                warnings.simplefilter("error", getpass.GetPassWarning)
                try:
                    key = getpass.getpass("SIU key (hidden): ").strip()
                except getpass.GetPassWarning:
                    raise ValueError("Open a terminal that hides input.") from None
        if not key or not key.isascii() or not key.isprintable() or " " in key:
            raise ValueError("Use a terminal or set SIU_AI_KEY in this process.")
        self._key = key
        self.calls = []

    def request(self, route, payload=None):
        if route not in ("models", "chat/completions", "decisions"):
            raise ValueError("Unsupported SIU route.")
        port = os.environ.get("SIU_LOOPBACK_PORT")
        if port:
            # Optional lab-only route through a local CONNECT forwarder. Validate SIU TLS normally.
            conn = HTTPSConnection("127.0.0.1", int(port), timeout=120)
            conn.set_tunnel("api.cs.siu.edu", 443)
        else:
            conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
        try:
            conn.request("GET" if payload is None else "POST", "/v1/" + route,
                         None if payload is None else json.dumps(payload),
                         {"Content-Type": "application/json", "Authorization": "Bearer " + self._key})
            r = conn.getresponse()
            if r.status != 200:
                raise RuntimeError(f"SIU returned HTTP {r.status} on {route}. Check access and budget before retrying.")
            self.calls.append(route)
            return json.load(r)
        except (HTTPException, OSError, ValueError):
            raise RuntimeError("No valid SIU reply. Check campus or VPN access and the route.") from None
        finally:
            conn.close()

    def check(self):
        ids = {d["id"] for d in self.request("models")["data"]}
        missing = {CHAT, DECIDE} - ids
        if missing:
            raise RuntimeError("Unavailable models: " + ", ".join(sorted(missing)))
        return [CHAT, DECIDE]

    def qwen(self, prompt):
        body = {"model": CHAT, "max_tokens": 1600, "stream": False, "reasoning_effort": "low",
                "messages": [{"role": "user", "content": prompt + "\nReturn one JSON object only. No markdown."}]}
        answer = self.request("chat/completions", body)["choices"][0]
        content = (answer["message"].get("content") or "").strip()
        if self._key in content or answer["finish_reason"] == "length":
            raise ValueError("SIU response withheld or incomplete.")
        try:
            result = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", content))
        except ValueError:
            raise ValueError("Unexpected model format. Do not score this run.") from None
        if not isinstance(result, dict):
            raise ValueError("Expected an object.")
        return result

    def classify(self, rows, context=""):
        query = {r["id"]: r["text"] for r in rows}
        result = self.qwen(RULE + "\n" + context + "\nMap each ID to one lowercase label only. Keep the same keys.\n"
                           + json.dumps(query))
        if set(query) != set(result) or any(v not in LABELS for v in result.values()):
            raise ValueError("Mismatched ticket IDs or labels. Do not score this run.")
        return [result[k] for k in query]

    def d3(self, text):
        body = {"model": DECIDE, "input": text,
                "questions": [{"name": "topic", "type": "choice", "instructions": RULE,
                               "choices": [{"value": k} for k in LABELS]}]}
        answers = self.request("decisions", body)["answers"]
        label = next((a.get("choice") for a in answers if a.get("name") == "topic"), None)
        if label not in LABELS:
            raise ValueError("D3 returned no supported choice.")
        return label


if __name__ == "__main__":
    api = Gateway()
    print("GET /v1/models", api.check())
    demo = [{"id": "P1", "text": "I cannot sign into my student email account."}]
    print("POST /v1/chat/completions", api.classify(demo))
    print("POST /v1/decisions", api.d3(demo[0]["text"]))
