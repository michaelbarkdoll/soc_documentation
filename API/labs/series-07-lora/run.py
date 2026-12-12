"""Series 7 terminal and read-only local web report. One run per invocation."""
import argparse
import sys
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from experiment import display, run
from tasks import read
from siu import Gateway


def labels(record):
    local = ("CPU run" if record["cpu"] else "CPU fixture") if record["lab"] >= 4 else "Local audit"
    return local + "  /  " + ("SIU live" if record["live"] else "SIU fixture")


def render(record):
    n = record["lab"]
    lesson = read(n, "lesson.json")
    message, head, table, details = display(record)
    e = lambda s: escape(str(s))
    line = "".join(f'<th scope="col">{e(h)}</th>' for h in head)
    body = "".join('<tr><th scope="row">' + e(row[0]) + '</th>' +
                   "".join(f'<td>{e(v)}</td>' for v in row[1:]) + "</tr>" for row in table)
    evidence = "".join(f'<li>{e(v)}</li>' for v in details)
    mode = "Changed example" if record["change"] else "First run"
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lab {n:02d} | {e(lesson['title'])}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f2f3f5;color:#182a38;font:18px/1.38 system-ui,sans-serif}}
main{{background:white;width:min(900px,100%);margin:auto;border-top:7px solid #720935;padding:23px 32px 32px}}
header{{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;color:#6b1434;font-weight:700;font-size:16px}}
h1{{margin:11px 0 7px;line-height:1.2;font-size:30px;letter-spacing:-.6px}}
p{{margin:8px 0 17px}}table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}
th,td{{text-align:left;padding:9px 13px;border-bottom:1px solid #c0cbd0}}thead{{color:white;background:#253e50}}
tbody tr:nth-child(even){{background:#f1f5f7}}caption{{text-align:left;color:#475862;font-size:16px;font-weight:700;margin:0 0 7px}}
section{{overflow:auto}}ul{{list-style:none;padding:0}}li{{margin:7px 0;overflow-wrap:anywhere}}
div{{border-left:4px solid #14736a;padding:0 14px;margin-top:18px}}summary{{font-weight:650;color:#720935;cursor:pointer}}
small{{font-size:16px}}@media(max-width:600px){{main{{padding:16px}}table{{font-size:16px}}th,td{{padding:7px}}}}
</style><main><header><span>SIU &nbsp; / &nbsp; Series 7 &nbsp; / &nbsp; Lab {n:02d}</span><span>{labels(record)}</span></header>
<h1>{e(lesson['title'])}</h1><p>{e(message)}</p>
<section aria-label="Results"><table><caption>{mode}</caption><thead><tr>{line}</tr></thead>
<tbody>{body}</tbody></table></section>
<div><ul>{''.join('<li>'+e(v)+'</li>' for v in details[:2 if n in (5,6) else 1])}</ul></div>
<details><summary>Inspect all evidence</summary><ul>{evidence}</ul></details>
<p><small>{e(lesson['question'])}</small></p></main></html>"""


def server(page):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.headers.get("Host") != "127.0.0.1:" + str(self.server.server_port):
                return self.send_error(403)
            if self.path != "/":
                return self.send_error(404)
            data = page.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *args):
            pass
    return HTTPServer(("127.0.0.1", 0), Handler)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("lab", type=int, choices=range(1, 9))
    modes = p.add_mutually_exclusive_group()
    for option in ("live", "fixture", "test"):
        modes.add_argument("--" + option, action="store_true")
    p.add_argument("--change", action="store_true")
    p.add_argument("--web", action="store_true")
    a = p.parse_args()
    if a.test:
        from verify import check
        check(a.lab)
        return
    try:
        api = Gateway() if a.live else None
        if api:
            print("Available:", *api.check())
        result = run(a.lab, change=a.change, fixture=a.fixture, api=api)
        print(labels(result))
        message, headers, rows, notes = display(result)
        print(message)
        for row in [headers] + rows:
            print(" | ".join(map(str, row)))
        for note in notes:
            print(note)
        if a.web:
            with server(render(result)) as srv:
                print(f"Open http://127.0.0.1:{srv.server_port}/  Stop with Ctrl+C.", flush=True)
                try:
                    srv.serve_forever()
                except KeyboardInterrupt:
                    pass
    except (ValueError, RuntimeError, KeyError, ImportError, IndexError, OSError) as exc:
        if isinstance(exc, ImportError):
            p.exit(1, "Toolkit missing. Follow SETUP.md or use --fixture.\n")
        if isinstance(exc, (KeyError, IndexError)):
            p.exit(1, "Missing response field. Check the model and data contract.\n")
        p.exit(1, f"Stopped. {exc}\n")


if __name__ == "__main__":
    main()
