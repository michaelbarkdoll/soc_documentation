"""Local adapter between a practice n8n workflow and the SIU gateway."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from threading import Lock
from siu import ask, failure

PORT = 7422
ROOT = Path(__file__).resolve().parent
ARTICLES = {
    "paused_job": ("P17", "Select your own paused job and choose Resume. If it pauses again, record the job number for staff."),
    "vpn_access": ("N04", "Open the campus VPN client and select Connect. If access fails, tell staff which step failed."),
}
TICKETS = json.loads((ROOT / "messages.json").read_text(encoding="utf-8"))
REFUND = "Select your paused job and choose Resume. Your print credit will be refunded automatically."


def topic_request(message):
    return (
        "Classify this fictional help-desk request. Return one code only. "
        "paused_job = a paused print job; vpn_access = using the campus VPN; "
        "unclear = the affected service is missing; other = any other specific issue.\n"
        "Ticket: " + message + "\nReply with exactly one of paused_job, vpn_access, unclear, other. "
        "Plain text. No formatting. No explanation. Code:"
    )


def draft_request(message, article):
    return (
        "Answer the fictional ticket in at most two short plain sentences. "
        "Use only this handbook excerpt, keep its conditions and do not make promises. "
        "Do not include a citation.\nTicket: " + message + "\nExcerpt: " + article
    )


class Desk:
    def __init__(self, client=None):
        self.client = client
        self.saved = json.loads((ROOT / "replies.json").read_text(encoding="utf-8"))
        self.cache = {}
        self.sent = 0
        self.lock = Lock()

    def request(self, prompt):
        if not self.client:
            if prompt not in self.saved:
                raise ValueError("No matching example")
            return self.saved[prompt], "Offline replay"
        with self.lock:
            if prompt in self.cache:
                return self.cache[prompt], "Earlier Qwen4 reply this session"
            if self.sent >= 8:
                raise ValueError("Session limit")
            self.sent += 1
            print("SIU request", self.sent, "of 8", flush=True)
            try:
                result = ask(self.client, prompt)
            except Exception as exc:
                print(failure(exc), flush=True)
                raise ValueError("No usable response") from None
            self.cache[prompt] = result
            return result, "Live Qwen4"

    def answer(self, path, row):
        key = row.get("ticket_id")
        message = row.get("message")
        exercise = row.get("example")
        if not isinstance(key, str) or key not in TICKETS or message != TICKETS[key]:
            raise ValueError("Unknown practice ticket")
        if row.get("exam_blocked") is not False or type(row.get("attempts")) is not int or row["attempts"] < 0:
            raise ValueError("Check desk fields")
        if exercise not in ("normal", "malformed", "refund"):
            raise ValueError("Unknown example")
        ticket = {k: row[k] for k in ("ticket_id", "message", "example", "attempts")}
        ticket.update(exam_blocked=False, review=row.get("review") is True)
        if path == "/classify":
            if exercise == "malformed" and key == "T103":
                topic = json.loads((ROOT / "first_attempt.json").read_text(encoding="utf-8"))["answer"]
                source = "Recorded reply to earlier prompt"
            elif exercise == "malformed":
                raise ValueError("Use T103 for this example")
            elif exercise == "refund" and key == "T101":
                topic, source = "paused_job", "Simulated refund case"
            else:
                topic, source = self.request(topic_request(message))
            valid = topic in ("paused_job", "vpn_access", "unclear", "other")
            return dict(ticket, issue=topic if valid else "invalid", classifier=source)
        if path != "/draft" or row.get("issue") not in ARTICLES:
            raise ValueError("Missing source")
        code, body = ARTICLES[row["issue"]]
        if row.get("article") != code or row.get("passage") != body:
            raise ValueError("Handbook mismatch")
        if (key, code) not in (("T101", "P17"), ("T109", "N04")):
            raise ValueError("No supported match")
        if exercise == "refund" and key == "T101":
            draft, source = REFUND, "Simulated refund case"
        else:
            draft, source = self.request(draft_request(message, body))
        if not 1 <= len(draft) <= 420 or any(s in draft for s in ("<", ">", "://", "\x00")):
            raise ValueError("Hold this draft")
        return dict(ticket, issue=row["issue"], article=code, passage=body, draft=draft,
                    classifier=row["classifier"], source=source)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        expected = "127.0.0.1:" + str(self.server.server_port)
        if (self.headers.get("Host") != expected or self.headers.get("Origin")
                or self.headers.get_content_type() != "application/json"
                or self.path not in ("/classify", "/draft")):
            return self.send_error(403)
        try:
            self.connection.settimeout(5)
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 4000:
                return self.send_error(413)
            item = json.loads(self.rfile.read(size))
            if not isinstance(item, dict):
                return self.send_error(400)
        except (ValueError, OSError):
            return self.send_error(400)
        try:
            result = self.server.desk.answer(self.path, item)
        except (ValueError, TypeError, KeyError):
            result = {"ticket_id": item.get("ticket_id"), "issue": "invalid",
                      "classifier": "Check input, connection or reply", "review": False}
        data = json.dumps(result).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)


def server(client=None, port=PORT):
    api = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    api.desk = Desk(client)
    return api
