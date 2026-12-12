"""Run one fictional planning exercise in the terminal or a local browser."""
import argparse
import getpass
import importlib.util
import json
import os
import secrets
import sys
import tempfile
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs

ROOT = Path(__file__).resolve().parent
LABS = {p.name[:2]: p for p in sorted(ROOT.glob("[0-9][0-9]-*")) if p.is_dir()}
CASES = {"normal": "Original", "change": "Change", "error": "Error"}
# The course uses local evidence only. Do not inherit a hosted tracing session.
for name in ("LANGCHAIN_TRACING_V2", "LANGSMITH_TRACING", "LANGCHAIN_TRACING"):
    os.environ[name] = "false"


def key():
    if not os.environ.get("SIU_AI_KEY", "").strip():
        if not sys.stdin.isatty():
            raise ValueError("Open an interactive terminal for the private key prompt.")
        os.environ["SIU_AI_KEY"] = getpass.getpass("SIU AI key (hidden): ").strip()
    from planner.gateway import credential
    credential()


def exercise(number, starter=False):
    folder = LABS[number]
    slot = "starter" if starter else "solved"
    lesson = json.loads((folder / "lesson.json").read_text(encoding="utf-8"))
    spec = importlib.util.spec_from_file_location(f"s03_{number}_{slot}", folder / (slot + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    sys.path.insert(0, str(folder))
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path.pop(0)
    return lesson, module.run


def execute(task, case, live):
    with tempfile.TemporaryDirectory(prefix="cedar-") as directory:
        result = task(case, live, Path(directory))
    if not isinstance(result, dict) or not result:
        raise ValueError("Expected named result fields.")
    token = os.getenv("SIU_AI_KEY", "")
    output = {str(k): str(v) for k, v in result.items()}
    if token and token in str(output):
        raise ValueError("Unsafe output")
    return output


def message(exc):
    code = getattr(exc, "status_code", None) or getattr(getattr(exc, "response", None), "status_code", None)
    if code in (401, 403):
        return "Check key access with SIU and start a fresh terminal."
    if code == 429:
        return "The gateway is busy. Wait before trying the same case again."
    if code:
        return f"HTTP {code}. Check the model list and the gateway status."
    return f"{type(exc).__name__}. Check the lab files, campus connection and setup instructions."


def page(lesson, token, case, output, live, starter):
    n = escape(lesson["id"])
    title = escape(lesson["title"])
    mode = "SIU live" if live else "Offline practice"
    version = "starter.py" if starter else "solved.py"
    buttons = "".join(
        f'<label><input type="radio" name="case" value="{c}" {"checked" if case == c else ""}>'
        f' {label}</label>' for c, label in CASES.items() if not live or c == "normal")
    fields = "".join(f"<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>" for k, v in output.items())
    if fields:
        evidence = f'<h2>{CASES[case]} result</h2><dl>{fields}</dl>'
    else:
        evidence = f'<h2>Before you run</h2><p>{escape(lesson["predict"])}</p>'
    form = f"""<form action="/run" method="post">
      <input type="hidden" name="ticket" value="{token}">
      <fieldset><legend>Practice case</legend>{buttons}<button>Run case</button></fieldset></form>"""
    if live and output:
        form = "<p>This live comparison is complete. Stop the server in your terminal.</p>"
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lab {n}. {title}</title><style>{(ROOT/'planner'/'screen.css').read_text(encoding='utf-8')}</style>
<main><header><b>CEDAR COLLEGE &nbsp; / &nbsp; LAB {n}</b><strong>{mode}</strong></header>
<section><h1>{title}</h1><p>{escape(lesson['question'])}</p>
{form}{evidence}
<footer>Fictional catalog &nbsp; / &nbsp; {version}</footer></section></main></html>"""


def server(lesson, task, live=False, starter=False):
    ticket = secrets.token_urlsafe()
    used = False

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def send_page(self, case="normal", output=None, status=200):
            data = page(lesson, ticket, case, output or {}, live, starter).encode()
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; "
                             "form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path != "/" or self.headers.get("Host") != host:
                return self.send_error(404)
            self.send_page()

        def do_POST(self):
            nonlocal used
            if (self.path != "/run" or self.headers.get("Host") != host or
                    self.headers.get("Origin", origin) != origin or
                    self.headers.get_content_type() != "application/x-www-form-urlencoded"):
                return self.send_error(403)
            length = self.headers.get("Content-Length", "")
            if not length.isdigit() or len(length) > 4 or not 0 < int(length) <= 512:
                return self.send_error(400)
            params = parse_qs(self.rfile.read(int(length)).decode("ascii", "replace"))
            if params.get("ticket") != [ticket]:
                return self.send_error(403)
            cases = params.get("case", [])
            if len(cases) != 1 or cases[0] not in CASES or (live and cases != ["normal"]):
                return self.send_error(400)
            if live and used:
                return self.send_error(409)
            used = True
            try:
                result = execute(task, cases[0], live)
            except Exception as err:
                return self.send_page(cases[0], {"Run stopped": message(err)}, 502)
            self.send_page(cases[0], result)

    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    host = f"127.0.0.1:{httpd.server_port}"
    origin = "http://" + host
    return httpd


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("lab", nargs="?", choices=LABS)
    ap.add_argument("--case", choices=CASES, default="normal")
    ap.add_argument("--web", action="store_true", help="Start the local case selector")
    ap.add_argument("--starter", action="store_true", help="Run your starter.py")
    ap.add_argument("--live", action="store_true", help="Use SIU for Original only")
    ap.add_argument("--models", action="store_true", help="Check access to the three SIU models")
    args = ap.parse_args()
    if not (args.lab or args.models):
        ap.error("Choose a lab number or --models.")
    if (args.web or args.live) and args.case != "normal":
        ap.error("For Change or Error, use the offline web selector or the offline CLI.")
    try:
        if args.models or args.live:
            key()
        else:
            os.environ.pop("SIU_AI_KEY", None)
        if args.models:
            from planner.gateway import discover
            models = discover()
            for model, available in models.items():
                print(model, "listed" if available else "missing")
            return 0 if all(models.values()) else 1
        lesson, task = exercise(args.lab, args.starter)
        print("SIU live" if args.live else "Offline practice", "-", lesson["title"])
        if args.web:
            with server(lesson, task, args.live, args.starter) as site:
                print(f"Open http://127.0.0.1:{site.server_port}/   Stop with Ctrl+C.", flush=True)
                site.serve_forever()
        else:
            for label, value in execute(task, args.case, args.live).items():
                print(f"{label}: {value}")
    except KeyboardInterrupt:
        print("Stopped.")
    except Exception as err:
        if not args.live and not args.models:
            raise
        print(message(err), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
