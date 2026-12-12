"""The only network client in the series. Explicit SIU host, models and routes."""
import json
import math
import os
import re
import time
from http.client import HTTPSConnection, HTTPException

CHAT = "Qwen4-35B-A3B-128K"
EMBED = "Qwen3-Embedding-4B"
RERANK = "Qwen3-Reranker-4B"
INSTRUCTION = "Instruct: Retrieve campus handbook passages that answer the question.\nQuery: "


class GatewayError(RuntimeError):
    """Display only a short diagnostic. Never include headers or server bodies."""


class Gateway:
    def __init__(self):
        self.calls = []
        key = os.environ.get("SIU_AI_KEY", "").strip()
        if not key or not key.isascii() or not key.isprintable() or " " in key:
            raise GatewayError("Set SIU_AI_KEY privately before choosing Live.")
        self._key = key

    def _request(self, route, payload=None):
        # HTTPSConnection does not follow redirects or read other provider settings.
        delays = (15, 35, 60)
        for attempt in range(len(delays) + 1):
            conn = HTTPSConnection("api.cs.siu.edu", timeout=120)
            try:
                conn.request("GET" if payload is None else "POST", "/v1/" + route,
                             None if payload is None else json.dumps(payload),
                             {"Authorization": "Bearer " + self._key,
                              "Content-Type": "application/json"})
                response = conn.getresponse()
                if response.status == 200:
                    result = json.load(response)
                    model = payload["model"] if payload else "catalog"
                    record = {"route": "/v1/" + route, "model": model}
                    if attempt:
                        record["retries_429"] = attempt
                    self.calls.append(record)
                    return result
                if response.status != 429 or attempt == len(delays):
                    tip = {401: "Check your SIU key.", 403: "Check access to this model.",
                           429: "Wait for the active request to finish."}
                    raise GatewayError(f"SIU HTTP {response.status} on {route}. " +
                                       tip.get(response.status, "Check the route and try again later."))
                header = (response.getheader("Retry-After") or "").strip()
                delay = int(header) if re.fullmatch("[0-9]+", header) else delays[attempt]
                if delay > 120:
                    # Never retry sooner than requested or block this lab indefinitely.
                    raise GatewayError(f"SIU HTTP 429 on {route}. Retry later.")
            except (OSError, HTTPException, ValueError):
                raise GatewayError("Check campus or VPN access, TLS and SIU availability.") from None
            finally:
                conn.close()
            time.sleep(delay)

    def discover(self):
        try:
            ids = {row["id"] for row in self._request("models")["data"]}
        except (TypeError, KeyError):
            raise GatewayError("Unexpected SIU model catalog.") from None
        expected = [CHAT, EMBED, RERANK]
        missing = [model for model in expected if model not in ids]
        if missing:
            raise GatewayError("Unavailable SIU models: " + ", ".join(missing))
        return expected

    def vectors(self, texts):
        data = self._request("embeddings", {"model": EMBED, "input": texts,
                                            "encoding_format": "float"})
        try:
            rows = sorted(data["data"], key=lambda r: r["index"])
            values = [row["embedding"] for row in rows]
            if ([r["index"] for r in rows] != list(range(len(texts)))
                    or not all(type(r["index"]) is int for r in rows)
                    or not values or not values[0]
                    or any(len(v) != len(values[0]) or not all(map(math.isfinite, v))
                           or not any(v) for v in values)):
                raise ValueError
            return values
        except (KeyError, TypeError, ValueError):
            raise GatewayError("Invalid SIU embedding order, length or values.") from None

    def reorder(self, query, texts):
        data = self._request("rerank", {"model": RERANK, "query": query,
                                        "documents": texts, "top_n": len(texts)})
        try:
            order = [(r["index"], r["relevance_score"]) for r in data["results"]]
            if (sorted(i for i, _ in order) != list(range(len(texts)))
                    or not all(type(i) is int and math.isfinite(s) for i, s in order)):
                raise ValueError
            return sorted(order, key=lambda pair: -pair[1])
        except (KeyError, TypeError, ValueError):
            raise GatewayError("Invalid SIU reranking positions or scores.") from None

    def generate(self, system, items):
        messages = [{"role": "system", "content": system},
                    {"role": "user", "content": json.dumps(items)}]
        result = self._request("chat/completions", {
            "model": CHAT, "messages": messages, "reasoning_effort": "low",
            "max_tokens": 2100, "temperature": 0, "stream": False,
            "response_format": {"type": "json_object"}})
        try:
            choice = result["choices"][0]
            text = choice["message"]["content"].strip()
            if choice["finish_reason"] == "length" or self._key in text:
                raise ValueError
            obj = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", text))
            if not isinstance(obj, dict) or set(obj) != set(items):
                raise ValueError
            return obj
        except (ValueError, KeyError, TypeError, AttributeError, IndexError):
            raise GatewayError("Qwen4 did not return the requested JSON keys. Try once more.") from None


def check():
    """One catalog lookup and three tiny POSTs. No response bodies in the log."""
    gate = Gateway()
    ids = gate.discover()
    question = "Where is the blue box?"
    choices = ["The blue box is in the library.", "Return tools by Friday."]
    vectors = gate.vectors([INSTRUCTION + question, *choices])
    ranking = gate.reorder(question, choices)
    answer = gate.generate('Reply as a JSON object with key "Q" and a one-word location.',
                           {"Q": [question, choices[0]]})
    if ranking[0][0] != 0 or "library" not in str(answer["Q"]).casefold():
        raise GatewayError("The SIU route check did not identify the library.")
    return {"models": ids, "dimensions": len(vectors[0]), "calls": gate.calls, "passed": True}
