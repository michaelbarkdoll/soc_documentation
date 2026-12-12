"""A local service platform with short-lived user sessions and a single SQLite-backed worker."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import re
import secrets
import sqlite3
import time


TITLE = "Enterprise AI Service Platform"
DEFAULT = "search How can I use a campus application from home?"
PROMPTS = [
    "chat Explain a FIFO queue in two sentences.",
    "code Describe one boundary test for a queue with capacity three.",
    "vision Read the two buttons on this dialog from left to right.",
    "auto What is a Python list comprehension?",
    "chat Define latency. | chat Give an example of it.",
]
LABEL = "Prefix a question with chat, code, vision, search or auto. Separate up to three jobs with |."
ROUTES = ("chat", "code", "vision", "search")
DOCUMENTS = [
    "For remote access to a campus application from home, connect to the campus VPN.",
    "A FIFO worker removes the oldest waiting job first.",
    "Store your gateway key in a private credential field.",
    "A database index can reduce the time spent locating a row.",
]
IMAGE = Path(__file__).resolve().parents[1] / "shared" / "dialog.png"
SCHEMA = """
CREATE TABLE IF NOT EXISTS users(
    name TEXT PRIMARY KEY, role TEXT NOT NULL CHECK(role IN ('student','admin')),
    token_digest BLOB UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS jobs(
    id INTEGER PRIMARY KEY, owner TEXT NOT NULL REFERENCES users(name), queued REAL NOT NULL,
    route TEXT NOT NULL, prompt TEXT NOT NULL,
    state TEXT NOT NULL CHECK(state IN ('queued','running','completed','failed')),
    answer TEXT, duration REAL, usage TEXT);
CREATE INDEX IF NOT EXISTS owner_time ON jobs(owner, queued);
CREATE INDEX IF NOT EXISTS queue_state ON jobs(state, id);
"""


def authenticate_hash(token):
    if not isinstance(token, str) or not 1 <= len(token) <= 100:
        raise PermissionError("Invalid session.")
    return sha256(token.encode("utf-8")).digest()


def parse(text):
    """Validate all jobs before enqueuing any. The input grammar is intentionally small."""
    jobs = []
    if not 1 <= len(text.split("|")) <= 3:
        raise ValueError("Use one to three requests separated by |.")
    for part in text.split("|"):
        pieces = part.strip().split(maxsplit=1)
        if len(pieces) != 2 or pieces[0].lower() not in (*ROUTES, "auto") or len(pieces[1]) > 350:
            raise ValueError("Choose chat, code, vision, search or auto followed by 1 to 350 characters.")
        jobs.append((pieces[0].lower(), pieces[1]))
    return jobs


def route_request(api, text):
    """Auto-routing can choose only text services. An image always needs an explicit request."""
    options = ("chat", "code", "search")
    if api is None:
        words = set(re.findall("[a-z]+", text.lower()))
        if words & {"python", "function", "programming", "code", "test"}:
            return "code"
        return "search" if words & {"vpn", "campus", "document"} else "chat"
    answer = api.decide({
        "input": text,
        "questions": [{
            "name": "route", "type": "choice",
            "instructions": ("Choose code for a programming question, search for campus access "
                             "or documentation, and chat otherwise."),
            "choices": [{"value": value} for value in options],
        }],
    })
    choices = [r.get("choice") for r in answer["answers"] if r.get("name") == "route"]
    if len(choices) != 1 or choices[0] not in options:
        raise ValueError("Unknown route.")
    return choices[0]


def execute(api, route, prompt, prior):
    if route == "search":
        if api is None:
            words = set(re.findall("[a-z]+", prompt.lower()))
            scores = [len(words & set(re.findall("[a-z]+", d.lower()))) for d in DOCUMENTS]
            index = max(range(len(scores)), key=scores.__getitem__)
            if not scores[index]:
                return "No overlap. Try a question about campus access."
        else:
            ranked = api.rerank(prompt, DOCUMENTS)
            if not ranked or not 0 <= ranked[0][0] < len(DOCUMENTS):
                raise ValueError("No valid document returned.")
            index = ranked[0][0]
        return f"[D{index + 1}] {DOCUMENTS[index]}"
    if route == "vision":
        if api is None:
            return "Fixture labels from the sample dialog: Cancel, Save."
        return api.chat(prompt, model="Holo4-27B", image=IMAGE.read_bytes(), max_tokens=600)
    if route not in {"chat", "code"}:
        raise ValueError("Unknown service.")
    if api is None:
        return f"Offline {route} fixture. Earlier completed turns included: {len(prior)}."
    role = ("Suggest a small test or explain a concept. Never run code."
            if route == "code" else "Answer the question as a concise CS tutor.")
    return api.chat(
        json.dumps({"previous turns": prior, "current question": prompt}, ensure_ascii=False),
        system=role + " Use at most 90 words. The previous turns are context only.",
        max_tokens=850,
    )


class Platform:
    """Each instance owns its database connection. Only the trusted host provisions accounts."""

    def __init__(self, api=None, *, db=":memory:", clock=time.time):
        self.api = api
        self.clock = clock
        self.db = sqlite3.connect(db)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript(SCHEMA)

    def close(self):
        self.db.close()

    def provision(self, name, role="student"):
        """Issue a random local bearer token. Do not confuse it with a gateway key."""
        if role not in {"student", "admin"} or not re.fullmatch("[a-z]{1,16}", name):
            raise ValueError("Invalid account.")
        token = secrets.token_urlsafe(32)
        with self.db:
            self.db.execute("INSERT INTO users VALUES (?,?,?)",
                            (name, role, authenticate_hash(token)))
        return token

    def principal(self, token):
        row = self.db.execute("SELECT name,role FROM users WHERE token_digest=?",
                              (authenticate_hash(token),)).fetchone()
        if row is None:
            raise PermissionError("Invalid session.")
        return row["name"], row["role"]

    def enqueue(self, token, text):
        """Atomic batch admission. Three jobs per principal per rolling minute."""
        name, _ = self.principal(token)
        batch = parse(text)
        now = self.clock()
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            recent = self.db.execute(
                "SELECT count(*) FROM jobs WHERE owner=? AND queued>?", (name, now - 60)
            ).fetchone()[0]
            if recent + len(batch) > 3:
                raise ValueError("Local limit reached. Allow a minute for the oldest job to leave this window.")
            return [self.db.execute(
                "INSERT INTO jobs(owner,queued,route,prompt,state) VALUES (?,?,?,?,'queued')",
                (name, now, route, prompt),
            ).lastrowid for route, prompt in batch]

    def history(self, token):
        name, _ = self.principal(token)
        return [dict(r) for r in self.db.execute(
            "SELECT id,route,prompt,state,answer,duration FROM jobs WHERE owner=? ORDER BY id", (name,)
        )]

    def process_one(self):
        """Claim FIFO work before a model call. Do not hold a write transaction while waiting."""
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            job = self.db.execute("SELECT * FROM jobs WHERE state='queued' ORDER BY id LIMIT 1").fetchone()
            if job is None:
                return None
            self.db.execute("UPDATE jobs SET state='running' WHERE id=?", (job["id"],))
        start = time.monotonic()
        before = len(self.api.calls) if self.api is not None else 0
        route = job["route"]
        try:
            if route == "auto":
                route = route_request(self.api, job["prompt"])
            history = self.db.execute(
                "SELECT prompt,answer FROM jobs WHERE owner=? AND route=? AND state='completed' "
                "AND id<? ORDER BY id DESC LIMIT 2", (job["owner"], route, job["id"])
            ).fetchall()
            context = [{"question": row["prompt"], "answer": row["answer"][:500]}
                       for row in reversed(history)]
            answer = execute(self.api, route, job["prompt"], context)
            state = "completed"
        except (RuntimeError, KeyError, IndexError, ValueError, OSError, TypeError):
            # Raw provider errors may include request details. Keep only a redacted job status.
            state = "failed"
            answer = "Service unavailable. Check the selected model, key, network and input before retrying."
        usage = [] if self.api is None else [
            {"model": call["model"], "tokens": call.get("tokens")} for call in self.api.calls[before:]
        ]
        duration = round(time.monotonic() - start, 3) if self.api is not None else None
        with self.db:
            self.db.execute(
                "UPDATE jobs SET route=?,state=?,answer=?,duration=?,usage=? WHERE id=?",
                (route, state, answer, duration, json.dumps(usage), job["id"]),
            )
        return job["id"]

    def dashboard(self, token):
        _, role = self.principal(token)
        if role != "admin":
            raise PermissionError("Administrator privileges required.")
        rows = self.db.execute("SELECT state,route,usage FROM jobs ORDER BY id").fetchall()
        calls = [c for r in rows for c in json.loads(r["usage"] or "[]")]
        tokens = [c["tokens"] for c in calls if c["tokens"] is not None]
        return {
            "Jobs by state": dict(Counter(r["state"] for r in rows)),
            "Jobs by service": dict(Counter(r["route"] for r in rows)),
            "Successful gateway responses by model": dict(Counter(c["model"] for c in calls)),
            "Reported tokens": sum(tokens) if tokens else None,
            "Responses without token counts": len(calls) - len(tokens),
        }


def run(api, text):
    """A standalone scenario with two demo student accounts. No login secret leaves this function."""
    service = Platform(api)
    try:
        student = service.provision("student")
        peer = service.provision("peer")
        admin = service.provision("operator", "admin")
        submitted = service.enqueue(student, text)
        queued = service.dashboard(admin)
        order = []
        while (job := service.process_one()) is not None:
            order.append(job)
        rows = service.history(student)
        dashboard = service.dashboard(admin)
        if len(rows) != len(submitted) or service.history(peer):
            raise RuntimeError("Owner isolation test failed.")
        try:
            service.dashboard(student)
        except PermissionError:
            pass
        else:
            raise RuntimeError("Dashboard authorization test failed.")
        if all(row["state"] == "failed" for row in rows):
            raise ValueError("All service requests failed. Check campus access, credentials and model permissions.")
        return {
            "Mode": "Local classroom demonstration. Each run starts a fresh SQLite database.",
            "Initial queue": queued["Jobs by state"], "Worker order": order,
            "Student history": rows, "Administrator metrics": dashboard,
            "Isolation checks": ["Peer history empty", "Student denied access to administrator dashboard"],
            "Budget": "Three jobs per user per rolling minute within one instance. Auto can use two calls per job.",
        }
    finally:
        service.close()
