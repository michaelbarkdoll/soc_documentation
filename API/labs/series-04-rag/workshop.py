"""Keyboard-friendly browser view. The browser never receives the SIU key."""
from html import escape
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import secrets
from urllib.parse import parse_qs

from run import evaluate, explain, lesson

CSS = """
*{box-sizing:border-box}body{margin:0;background:#f4f3ee;color:#202731;font:17px/1.48 'Segoe UI',Arial,sans-serif}
main{margin:22px auto;width:min(96%,880px)}header{background:#53132d;color:white;padding:16px 24px;border-radius:12px 12px 0 0}
.top,form,.stats{display:flex;align-items:center;flex-wrap:wrap;gap:10px 18px}
.top{justify-content:space-between;font-size:14px;font-weight:650;letter-spacing:.035em}
h1{font-size:29px;line-height:1.2;margin:9px 0 2px}h2{font-size:21px;line-height:1.25;color:#561330;margin:0 0 8px}
section{background:white;padding:18px 24px;border:1px solid #d5d1cc;border-top:0}
p{margin:4px 0 12px}form{margin-top:12px}button{appearance:none;font:inherit;font-weight:650;cursor:pointer;padding:7px 16px;border:2px solid #125553;border-radius:6px;background:#125553;color:white}
button+button{background:white;color:#125553}button:hover{background:#183944;color:white}
:focus-visible{outline:3px solid #ae5101;outline-offset:3px}
.stats{background:#ecf5f2;border-left:5px solid #14605c;padding:9px 15px;margin:12px 0;justify-content:space-between}
.stats span{font-size:15px;font-weight:550;color:#164d49}.stats strong{display:block;font-size:21px;line-height:1.27;color:#142e35}
table{border-collapse:collapse;width:100%;font-size:16px;text-align:left}
th,td{padding:7px 9px;border-bottom:1px solid #d9dada;vertical-align:top;overflow-wrap:anywhere}
th{color:#263449;background:#eef0f4}tbody tr:nth-child(even){background:#f8f8fa}
caption{text-align:left;font-size:16px;font-weight:bold;color:#3f4755;padding:4px 0}
summary{cursor:pointer;color:#074f65;font-weight:bold;text-decoration:underline;margin:14px 0 0}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:15px/1.45 Consolas,monospace;background:#f4f4f7;padding:12px}
footer{font-size:14px;color:#444b52;padding:10px 2px}.scroll{overflow:auto}.scroll table{min-width:445px}
@media (max-width:600px){main{margin-top:6px}section,header{padding:14px}h1{font-size:24px}.stats{gap:8px 15px}}
"""


def text(value):
    return escape(str(value))


def result_view(result, variant):
    stats = "".join(f"<span>{text(k)}<strong>{text(v)}</strong></span>"
                    for k, v in result["metrics"].items())
    rows = result["rows"]
    keys = list(dict.fromkeys(k for row in rows for k in row))
    heads = "".join(f'<th scope="col">{text(k)}</th>' for k in keys)
    table = "".join("<tr>" + "".join(f"<td>{text(row.get(k, ''))}</td>" for k in keys)
                    + "</tr>" for row in rows)
    trace = text(json.dumps(result["trace"], indent=2, ensure_ascii=False))
    remote = text(json.dumps(result["calls"], indent=2, ensure_ascii=False))
    check = "" if result["passed"] else "<p role='alert'>A check failed. Inspect the trace.</p>"
    return f"""<section id="result"><h2>{'First run' if variant == 'base' else 'Changed run'}</h2>
<p>{text(result['summary'])}</p>{check}<div class="stats">{stats}</div>
<div class="scroll" tabindex="0" role="region" aria-label="Scrollable evidence table">
<table><caption>Evidence</caption><thead><tr>{heads}</tr></thead><tbody>{table}</tbody></table></div>
<details><summary>Inspect the trace</summary><pre>{trace}</pre></details>
<details><summary>Check SIU requests</summary><pre>{remote}</pre></details></section>"""


def page(n, token, live, mode, variant, result=None, problem=None):
    info = lesson(n)
    title = text(info["title"])
    marker = "Live SIU" if live else "Offline fixtures"
    main = result_view(result, variant) if result else ""
    if problem:
        main = f'<section role="alert"><h2>Check this run</h2><p>{text(problem)}</p></section>'
    if not main:
        main = f"""<section><h2>Make a prediction</h2><p>{text(info['predict'])}</p>
<h2>What will change?</h2><p>{text(info['change'])}</p></section>"""
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | SIU Series 4</title><style>{CSS}</style>
<main><header><div class="top"><span>SIU &nbsp; / &nbsp; SERIES 4 &nbsp; / &nbsp; LAB {n:02d}</span>
<span>{marker} &nbsp; · &nbsp; {text(mode.capitalize())}</span></div><h1>{title}</h1></header>
<section><p>{text(info['question'])}</p>
<form method="post" action="/run">
<input type="hidden" name="token" value="{token}">
<button name="variant" value="base">Run example</button><button name="variant" value="change">Try the change</button></form></section>
{main}<footer>Juniper Ridge College is fictional. Stop the server with Ctrl+C in the terminal.</footer></main></html>"""


def make_server(n, live, mode, work, change=False):
    token = secrets.token_urlsafe(24)
    selected = "change" if change else "base"

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def send(self, status, html):
            raw = html.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Security-Policy",
                             "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            if self.path != "/" or self.headers.get("Host") != host:
                return self.send(404, "Use the printed address.")
            self.send(200, page(n, token, live, mode, selected))

        def do_POST(self):
            if (self.path != "/run" or self.headers.get("Host") != host or
                    self.headers.get("Origin") != "http://" + host):
                return self.send(403, "Return to the printed address.")
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 1 <= size <= 512:
                    raise ValueError
                fields = parse_qs(self.rfile.read(size).decode("ascii"), strict_parsing=True)
                if fields.get("token") != [token]:
                    return self.send(403, "Reopen the page in the same tab.")
                if fields.get("variant") not in (["base"], ["change"]):
                    raise ValueError
            except ValueError:
                return self.send(400, "Choose Run example or Try the change.")
            variant = fields["variant"][0]
            try:
                value = evaluate(n, live, variant, mode, work)
                self.server.last_result = value
                self.send(200 if value["passed"] else 422, page(n, token, live, mode, variant, value))
            except Exception as error:
                self.send(422, page(n, token, live, mode, variant, problem=explain(error)))

    server = HTTPServer(("127.0.0.1", 0), Handler)
    host = f"127.0.0.1:{server.server_port}"
    server.url = "http://" + host
    return server


def serve(n, live, mode, work, change):
    with make_server(n, live, mode, work, change) as server:
        print("Open", server.url + "/", "and keep this terminal open. Ctrl+C stops the server.", flush=True)
        if change:
            print("Select Try the change to run the second case.")
        server.serve_forever()
