"""Small fixed probes. Only the SIU HTTPS connection accepts the SIU key."""
import getpass
import hmac
import http.client as http
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import math
import os
import re
import sys
import time

from operations import fixture, metrics

CHAT = "Qwen4-35B-A3B-128K"
EMBED = "Qwen3-Embedding-4B"
SIU = "api.cs.siu.edu"
LOCAL = "127.0.0.1"


class ProbeError(Exception):
    """Safe to display. Never interpolate upstream messages, headers or keys."""


def credential(name):
    val = os.environ.get(name, "").strip()
    if not val and sys.stdin.isatty():
        val = getpass.getpass(name + " (hidden): ").strip()
    if not val or not val.isascii() or any(c.isspace() for c in val):
        raise ProbeError("Supply " + name + " privately in your terminal.")
    if name == "S06_TOKEN" and not re.fullmatch(r"sk-[0-9a-f]{64}", val):
        raise ProbeError("Generate a separate local token as shown in stack/README.md.")
    return val


def call(port, path, key="", body=None, timeout=75):
    """No redirects, debug logging, remote retries or variable Internet destinations."""
    if port == 443:
        proxy = os.getenv("S06_RELAY_PORT")
        if proxy:
            conn = http.HTTPSConnection(LOCAL, int(proxy), timeout=timeout)
            conn.set_tunnel(SIU, 443)
        else:
            conn = http.HTTPSConnection(SIU, timeout=timeout)
    elif port in (18632, 18633, 18634):
        conn = http.HTTPConnection(LOCAL, port, timeout=timeout)
    else:
        raise ProbeError("Unexpected destination.")
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = "Bearer " + key
    try:
        data = None if body is None else json.dumps(body).encode()
        start = time.perf_counter_ns()
        conn.request("GET" if data is None else "POST", path, data, headers)
        with conn.getresponse() as res:
            if res.status != 200:
                raise ProbeError(f"Port {port} {path} returned HTTP {res.status}. Stop and check the guide.")
            raw = res.read(2_000_000)
            elapsed = round((time.perf_counter_ns() - start) / 1e6, 1)
            return ({} if path.startswith("/health") else json.loads(raw)), elapsed
    except (OSError, http.HTTPException, ValueError):
        raise ProbeError(f"No valid response from port {port} at {path}. Check the host and network.") from None
    finally:
        conn.close()


def discover(key):
    doc, _ = call(443, "/v1/models", key)
    models = {m["id"] for m in doc["data"]}
    return {name: name in models for name in (CHAT, EMBED)}


def chat(n, key, alias=False):
    spec = fixture(n)
    model = "campus-chat" if alias else CHAT
    request = {"model": model, "temperature": 0, "reasoning_effort": "low", "max_tokens": 1024,
               "messages": [{"role": "user", "content": spec["task"] + " Reply with one word only."}]}
    reply, duration = call(18633 if alias else 443, "/v1/chat/completions", key, request)
    content = reply["choices"][0]["message"]["content"] or ""
    answer = content.strip().strip("*.!\"' ").upper()
    usage = reply["usage"]
    counts = {k: int(usage[k]) for k in ("prompt_tokens", "completion_tokens", "total_tokens")}
    if counts["total_tokens"] != counts["prompt_tokens"] + counts["completion_tokens"]:
        raise ProbeError("Token counts do not add up.")
    if answer != spec["answer"]:
        raise ProbeError("Model returned a different answer or format. Record a mismatch.")
    return {"model": model, "http": 200, "ms": duration, "answer": answer, **counts}


def embeddings(key):
    sentence = ["Instruct: Find an operations procedure.\nQuery: restore service after a bad release",
                "Roll back a failed deployment to the last healthy release.",
                "The cafeteria serves lunch at noon."]
    reply, ms = call(443, "/v1/embeddings", key, {"model": EMBED, "input": sentence})
    rows = sorted(reply["data"], key=lambda r: r["index"])
    if [r["index"] for r in rows] != [0, 1, 2]:
        raise ProbeError("Expected three embedding rows.")
    q, good, distractor = (r["embedding"] for r in rows)

    def cosine(v):
        if len(v) != len(q) or not v:
            raise ProbeError("Mismatched embedding dimensions.")
        return sum(a*b for a, b in zip(q, v)) / (math.hypot(*q) * math.hypot(*v))

    scores = [cosine(v) for v in (good, distractor)]
    if not scores[0] > scores[1]:
        raise ProbeError("Rollback did not rank first.")
    return {"model": EMBED, "http": 200, "ms": ms, "dimensions": len(q),
            "rollback": round(scores[0], 4), "cafeteria": round(scores[1], 4)}


def live(n, key):
    result = {"direct": chat(n, key)}
    if n == "05":
        result["ranking"] = embeddings(key)
    return result


def health():
    values = {}
    for name, port, path in (("proxy", 18633, "/health/liveliness"), ("client", 18632, "/health")):
        try:
            _, ms = call(port, path, timeout=3)
            values[name] = {"http": 200, "ms": ms}
        except ProbeError as exc:
            raise ProbeError(f"{name} check failed. {exc}") from None
    return values


def stack(n):
    if n in ("08", "09"):
        values = health()
        if n == "08":
            # Measure only localhost checks, never gateway traffic.
            values["local client checks"] = metrics(
                {"ms": call(18632, "/health", timeout=3)[1]} for _ in range(5))
        return values
    if n not in ("02", "03", "04", "05", "10"):
        raise ProbeError("Use --live for the direct task or --web for offline practice.")
    token = credential("S06_TOKEN")
    if token == os.environ.get("SIU_AI_KEY"):
        raise ProbeError("Use separate credentials.")
    if n == "02":
        response, _ = call(18632, "/probe", token, {}, timeout=90)
        if response["answer"] != "BLOCK" or int(response["uid"]) != 10001:
            raise ProbeError("Unexpected container decision or UID.")
        return {"client": {"answer": "BLOCK", "uid": 10001, "ms": float(response["ms"])}}
    key = credential("SIU_AI_KEY")
    if token == key:
        raise ProbeError("Use separate credentials.")
    if n == "04":
        body = {"model": "tiny-local", "prompt": "The capital of France is",
                "temperature": 0, "max_tokens": 12}
        reply, ms = call(18634, "/v1/completions", token, body)
        completion = reply["choices"][0]["text"].strip()
        if not completion or reply["model"] != "tiny-local":
            raise ProbeError("Check the local model and its served name.")
        # Only allow ordinary words and punctuation from this public geography example.
        excerpt = completion[:100] if re.fullmatch(r"[A-Za-z ,.?!'\n]+", completion) else "[withheld]"
        return {"vllm": {"model": "tiny-local", "ms": ms, "completion": excerpt,
                         "tokens": int(reply["usage"]["total_tokens"]),
                         "contains_paris": "paris" in completion.casefold()}, "direct": chat(n, key)}
    if n == "05":
        return {"alias": chat(n, token, True), "ranking": embeddings(key)}
    values = health() if n == "10" else {}
    values.update(direct=chat(n, key), alias=chat(n, token, True))
    return values


def service():
    """Non-root Linux container. Health never sends a model prompt."""
    uid = os.getuid()
    token = credential("S06_TOKEN")
    key = credential("SIU_AI_KEY")
    if not uid or key == token:
        raise ProbeError("Check the non-root account and separate credentials.")

    def ready():
        port = os.environ.get("S06_PROXY_PORT", "")
        if not port:
            return True
        if port != "18633":
            return False
        try:
            call(18633, "/health/liveliness", timeout=1)
            return True
        except ProbeError:
            return False

    class Service(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def send_json(self, status, content):
            data = json.dumps(content).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path != "/health":
                return self.send_json(404, {})
            ok = ready()
            self.send_json(200 if ok else 503, {"uid": uid, "ready": ok})

        def do_POST(self):
            if self.path != "/probe":
                return self.send_json(404, {})
            # Drain the fixed empty object before closing the HTTP/1.0 stream.
            # No caller-supplied prompt or destination is accepted.
            size = self.headers.get("Content-Length", "0")
            if size not in ("0", "2") or self.headers.get("Transfer-Encoding"):
                return self.send_json(400, {})
            if size == "2" and self.rfile.read(2) != b"{}":
                return self.send_json(400, {})
            auth = self.headers.get("Authorization", "")
            if not auth.isascii() or not hmac.compare_digest(auth, "Bearer " + token):
                return self.send_json(401, {})
            if not ready():
                return self.send_json(503, {})
            try:
                out = chat("02", key)
                self.send_json(200, {"uid": uid, **out})
            except (ProbeError, KeyError, IndexError, ValueError, TypeError):
                self.send_json(502, {})

    with HTTPServer((LOCAL, 18632), Service) as listener:
        listener.serve_forever()
