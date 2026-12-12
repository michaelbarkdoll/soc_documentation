"""Deterministic experiments. Nothing in this module sends a network request."""
from collections import deque
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABS = ("01-trace", "02-client", "03-proxy", "04-vllm", "05-routing",
        "06-queue", "07-limits", "08-dashboard", "09-deploy", "10-rollback")
FAULTS = {
    "01": ({"end_ms": 42}, "The end precedes the start. Measure both on the same monotonic clock."),
    "02": ({"uid": 0}, "User 0 is root. Set a positive USER in the client image."),
    "03": ({"alias": "unknown"}, "The alias is absent. Check the exact spelling before sending."),
    "04": ({"text": ""}, "The completion is empty. Check model readiness and output length."),
    "05": ({"task": "audio"}, "No audio route exists here. Choose embed or chat."),
    "06": ({"events": ["timeout", "timeout"], "max_attempts": 2},
           "Two timeouts spent the limit. Park the job for review."),
    "07": ({"budget": 0}, "No requests remain. Defer new work, including fallback."),
    "08": ({"latencies": []}, "No measurements. Report unknown instead of zero latency."),
    "09": ({"configured_port": 18639}, "The probe failed. Inspect the client port before restarting."),
    "10": ({"healthy": [False, False]}, "Both releases failed. Stop sending and investigate."),
}


def folder(n):
    return ROOT / next(name for name in LABS if name[:2] == n)


def fixture(n):
    return json.loads((folder(n) / "data.json").read_text(encoding="utf8"))


def queue_job(d):
    """A virtual clock advances instantly. The queue holds (ready time, attempt)."""
    pending = deque([(0, 1)])
    trace = []
    while pending:
        clock, attempt = pending.popleft()
        event = d["events"][attempt - 1]
        trace.append((clock, event))
        if event == "200":
            return trace, "complete"
        if attempt < min(d["max_attempts"], len(d["events"])):
            wait = 2 if event == "429" else 1
            pending.append((clock + wait, attempt + 1))
    return trace, "parked"


def schedule(d):
    """One failed primary, then a replacement. All calls are in-memory events."""
    pending = deque(f"J{i + 1}" for i in range(d["jobs"]))
    waves, completed = [], []
    left = d["budget"]
    # Reserve the extra attempt before starting any new primary.
    while pending and left > 0:
        wave = []
        while pending and len(wave) < d["slots"]:
            job = pending[0]
            reserve = int(job == "J1" or (not waves and "J1" in wave))
            if left <= reserve:
                break
            wave.append(pending.popleft())
            left -= 1
        if not wave:
            break
        waves.append(wave)
        for job in wave:
            if job == "J1":
                pending.appendleft("backup")
            else:
                completed.append("J1" if job == "backup" else job)
    return waves, completed, left


def metrics(events):
    """Allowlist aggregate numbers. Discard headers, payloads and request IDs."""
    times = sorted(row["ms"] for row in events)
    if not times:
        return {"Health": "unknown"}
    p95 = times[math.ceil(.95 * len(times)) - 1]
    return {"Samples": len(times), "Median": f"{times[(len(times)-1)//2]} ms",
            "p95": f"{p95} ms", "Health": "ALERT" if p95 > 500 else "OK"}


def experiment(n, mode="run"):
    spec = fixture(n)
    d = spec["base"].copy()
    if mode == "change":
        d.update(spec["change"])
    if mode == "error":
        patch, reason = FAULTS[n]
        d.update(patch)
        if n == "06":
            log, state = queue_job(d)
            assert state == "parked" and len(log) == 2
        if n == "07":
            assert not schedule(d)[0]
        if n == "08":
            assert metrics([])["Health"] == "unknown"
        return d, {"Status": "Stopped safely", "Remote calls": 0}, reason
    if n == "01":
        ms = d["end_ms"] - d["start_ms"]
        tokens = d["prompt_tokens"] + d["completion_tokens"]
        fields = {"Elapsed": f"{ms} ms", "Total tokens": tokens,
                  "500 ms target": "SLOW" if ms > 500 else "OK"}
        why = "Subtract start from end. Token counts measure the amount of text, not elapsed time."
    elif n == "02":
        ok = d["uid"] > 0 and d["mounted"]
        fields = {"User ID": d["uid"], "Secret present": d["mounted"],
                  "Ready": ok, "HTTP status": 200 if ok else 503}
        why = "The check needs both a non-root account and a secret supplied at runtime."
    elif n == "03":
        model = d["routes"].get(d["alias"], "unmapped")
        fields = {"Alias": d["alias"], "Upstream model": model,
                  "Decision": "stop" if model == "unmapped" else "route"}
        why = "Resolve the alias locally. If no rule matches, do not guess a destination."
    elif n == "04":
        fields = {"Completion": d["text"].strip(), "Contains Paris": "paris" in d["text"].lower()}
        why = "A substring check can accept a wrong answer such as “It is not Paris.” Read the text too."
    elif n == "05":
        chat = d["task"] == "chat"
        fields = {"Model": "Qwen4-35B-A3B-128K" if chat else "Qwen3-Embedding-4B",
                  "Route": "/v1/chat/completions" if chat else "/v1/embeddings",
                  "Output": "text" if chat else "vector"}
        why = "Chat generates a reply. An embedding represents an input as numbers for comparison."
    elif n == "06":
        log, state = queue_job(d)
        fields = {"Attempts": len(log), "Virtual clock": f"{log[-1][0]} s", "Job": state}
        why = " → ".join(f"{t} s ({event})" for t, event in log) + ". The local clock skips the waits."
    elif n == "07":
        waves, done, left = schedule(d)
        fields = {"Finished": len(done), "Spent": d["budget"] - left,
                  "Peak in flight": max(map(len, waves), default=0), "Deferred": d["jobs"]-len(done)}
        why = "Waves: " + " → ".join(" + ".join(w) for w in waves) + ". The backup completes J1."
    elif n == "08":
        fields = metrics({"ms": t, "private": "omit"} for t in d["latencies"])
        why = "Rank 5 of 5 determines p95. Only aggregate measurements appear in this dashboard."
    elif n == "09":
        ok = d["configured_port"] == d["expected_port"]
        fields = {"Client target": d["configured_port"], "Proxy port": d["expected_port"],
                  "Ready": ok, "HTTP status": 200 if ok else 503}
        why = "The proxy can be healthy while a client sends its check to the wrong port."
    elif n == "10":
        good = [name for name, up in zip(d["releases"], d["healthy"]) if up]
        fields = {"Latest": d["releases"][-1], "Selected": good[-1] if good else "stop",
                  "Action": "keep" if d["healthy"][-1] else "roll back"}
        why = "Choose the newest healthy release. Check the client again before resuming traffic."
    else:
        raise ValueError("Unknown lab")
    return d, fields, why
