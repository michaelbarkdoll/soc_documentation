"""Loopback-only fixture browser and a separate, opt-in Lab 08 health snapshot."""
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import re
from operations import experiment, fixture

CSS = """
*{box-sizing:border-box}
body{background:#f3f5f6;color:#142f37;margin:0;font-family:system-ui,sans-serif;font-size:18px}
main{margin:auto;max-width:964px;padding:18px 24px 26px}
header{display:flex;align-items:center;justify-content:space-between;padding-bottom:9px;border-bottom:3px solid #730f37;
color:#670c31;font-weight:700;font-size:16px}
h1{font-size:29px;margin:10px 0 11px;line-height:1.23}
h2{font-size:17px;color:#660f34;margin:0 0 5px}
p{margin:0;line-height:1.39}
section{background:#fff;border:1px solid #bac8ce;padding:12px 18px;margin:0 0 12px;border-radius:6px}
code{display:block;overflow-wrap:anywhere;font:17px/1.45 Consolas,monospace}
nav{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:12px}
button{background:white;color:#641634;cursor:pointer;font:650 17px system-ui;border:2px solid #74113a;
border-radius:5px;padding:8px 24px}
button[aria-pressed=true],button:hover{color:white;background:#711239}
button:focus-visible{outline-offset:3px;outline:3px solid #096785}
dl{display:flex;gap:15px 35px;flex-wrap:wrap;margin:0 0 7px}
dt{font-size:15px;font-weight:600;color:#394c53}
dd{margin:0;color:#07564b;font-weight:750;font-size:21px}
.result{border-left:5px solid #0a6559;padding-left:15px}
@media(max-width:600px){main{padding:12px}h1{font-size:24px}header{gap:14px}button{padding:8px 14px}}
"""


def page(n, mode):
    meta = fixture(n)
    data, result, reason = experiment(n, mode)
    controls = "".join(
        f'<button name="view" value="{k}" aria-pressed="{str(mode==k).lower()}">{label}</button>'
        for k, label in [("run", "Run fixture"), ("change", "Change one input"), ("error", "Try a fault")])
    values = "".join(f'<div><dt>{escape(k)}</dt><dd>{escape(str(v))}</dd></div>' for k, v in result.items())
    if mode == "start":
        report = f'<h2>Predict the outcome</h2><p>{escape(meta["predict"])}</p>'
    else:
        name = {"run": "Fixture result", "change": "Changed input", "error": "Local fault"}[mode]
        report = f'<h2>{name}</h2><dl>{values}</dl><p>{escape(reason)}</p>'
    title = escape(meta["title"])
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | SIU AI Gateway</title><style>{CSS}</style></head>
<body><main><header><span>SIU AI Gateway &nbsp; / &nbsp; Series 6 &nbsp; / &nbsp; Lab {n}</span>
<span>Offline practice</span></header><h1>{title}</h1>
<section><h2>Fixture input</h2><code>{escape(json.dumps(data))}</code></section>
<form action="/" method="get"><nav aria-label="Experiment">{controls}</nav></form>
<section class="result">{report}</section></main></body></html>"""


def server(n, port=18630):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
                return self.send_error(403)
            if self.path == "/health":
                return self.reply(b'{"status":"ready","mode":"offline"}', "application/json")
            view = {"/": "start", "/?view=run": "run", "/?view=change": "change",
                    "/?view=error": "error"}.get(self.path)
            if not view:
                return self.send_error(404)
            self.reply(page(n, view).encode(), "text/html")

        def reply(self, payload, mime):
            self.send_response(200)
            self.send_header("Content-Type", mime + "; charset=utf-8")
            self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def _dashboard_sample():
    """Collect once. Only validated numbers and fixed labels may reach the page."""
    import gateway

    try:
        data = gateway.stack("08")
        probes = []
        for name, label in (("client", "Client readiness"), ("proxy", "Proxy liveness")):
            status = data[name]["http"]
            ms = data[name]["ms"]
            if (type(status) is not int or status != 200 or
                    type(ms) not in (float, int) or not 0 <= ms <= 60000):
                raise ValueError
            probes.append((label, f"HTTP 200 in {ms:.1f} ms"))
        group = data["local client checks"]
        if type(group["Samples"]) is not int or group["Samples"] != 5:
            raise ValueError
        times = []
        for field in ("Median", "p95"):
            match = re.fullmatch(r"([0-9]{1,5}(?:\.[0-9]+)?) ms", group[field])
            if not match:
                raise ValueError
            times.append(float(match[1]))
        median, p95 = times
        state = "ALERT" if p95 > 500 else "OK"
        if not median <= p95 <= 60000 or group["Health"] != state:
            raise ValueError
        summary = [("Samples", "5"), ("Median", f"{median:.1f} ms"),
                   ("p95", f"{p95:.1f} ms"), ("Health", state)]
        return probes, summary
    except (gateway.ProbeError, OSError, KeyError, TypeError, ValueError, ArithmeticError):
        # Do not propagate a partial result, service message or credential.
        return None


def dashboard(port=18631):
    """Serve one redacted snapshot. A browser refresh never triggers another probe."""
    def fields(rows):
        return "<dl>" + "".join(
            f"<div><dt>{label}</dt><dd>{escape(value)}</dd></div>" for label, value in rows
        ) + "</dl>"

    sample = _dashboard_sample()
    if sample is None:
        status = 503
        report = """<section class="result"><h2>Snapshot unavailable</h2>
<p>Health is unknown. The local checks did not produce a complete sample.
Press Ctrl+C in the terminal, run <strong>python3 stack/stack.py status</strong>
and check both services before restarting the dashboard.</p></section>"""
    else:
        status = 200
        probes, summary = sample
        report = f"""<section><h2>Service checks</h2>{fields(probes)}
<p>These two local response times come from the initial checks.</p></section>
<section class="result"><h2>Five local client checks</h2>{fields(summary)}
<p>These five additional checks measure the client’s health endpoint.
Health shows ALERT when p95 exceeds 500 ms. With five samples, p95 is the slowest observation.</p></section>"""
    payload = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Local health dashboard | SIU AI Gateway</title><style>{CSS}</style></head>
<body><main><header><span>SIU AI Gateway &nbsp; / &nbsp; Series 6 &nbsp; / &nbsp; Lab 08</span>
<span>Local services</span></header><h1>Local health dashboard</h1>{report}
<section><h2>How to read this snapshot</h2>
<p>The dashboard checks loopback services once at startup. Reloading shows the same snapshot.
No prompt or model request goes to SIU. Compare this evidence with the offline fixture.
Stop the dashboard with Ctrl+C in its terminal.</p></section></main></body></html>""".encode("utf-8")

    class SnapshotHandler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
                return self.send_error(403)
            if self.path != "/":
                return self.send_error(404)
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    return ThreadingHTTPServer(("127.0.0.1", port), SnapshotHandler)
