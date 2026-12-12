"""Small loopback-only teaching interface. All HTML data is escaped server-side."""
import base64
import html
import json
import secrets
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.parse import parse_qs

from gateway import GatewayError

CSS = """
*{box-sizing:border-box}body{margin:0;color:#252332;font:17px/1.55 system-ui,sans-serif;background:#faf9f7}
header{background:#640f36;color:white;padding:1.15em max(5vw,calc((100vw - 1050px)/2));font-weight:650}
header span{float:right}main{max-width:1100px;padding:2em 25px;margin:auto}
h1,h2,h3,h4,h5{line-height:1.2;color:#640f36;margin:0 0 .55em}h1{font-size:clamp(2rem,5vw,3.25rem);letter-spacing:-.04em}
h2{font-size:1.55em;margin-top:1.2em}h3{font-size:1.17em;margin-top:1.5em}p{max-width:78ch}
a{color:#155564;text-underline-offset:3px}.question{font-size:1.18em}
form{padding:1.3em;background:white;border:1px solid #cdc7c9;border-top:4px solid #6e183e}
label{font-weight:bold}textarea,button,select{font:inherit;padding:.6em;border:1px solid #766572;border-radius:4px}
textarea{font:1em/1.5 Consolas,monospace;min-height:6.5em;display:block;width:100%;margin:.5em auto;resize:vertical}
button{background:#680e36;color:white;padding:.65em 1.15em;font-weight:600;cursor:pointer}
:focus-visible{outline:3px solid #006385;outline-offset:4px}summary{cursor:pointer;color:#5b1235}
table{border-collapse:collapse;background:white;width:100%;font-size:.95em}
th,td{border:1px solid #d2cbd0;text-align:left;vertical-align:top;padding:.55em .75em;min-width:5em;max-width:48ch;overflow-wrap:anywhere}
th{background:#eae2e6}tr:nth-child(even){background:#f7f6f6}pre{white-space:pre-wrap;overflow-wrap:anywhere;margin:.15em 0 .8em;font:inherit}
.scroll{overflow:auto;max-height:32em;margin:.5em 0 1.3em}dt{font-weight:bold}dd{margin:.25em 0 .65em 1em}
svg,img{max-width:100%;height:auto;background:white}svg{display:block;margin:auto;width:100%}
nav{display:flex;flex-wrap:wrap;gap:.4em 1em;margin:.75em 0}nav a{max-width:100%;overflow-wrap:anywhere}
#results{border-top:1px solid #a69aa1;margin-top:2em}footer{margin:2.5em 0;color:#574956}
@media(max-width:580px){main{padding:1em}header span{display:block;float:none}form{padding:1em}td,th{min-width:8em}}
"""


def esc(v):
    return html.escape(str(v))


def render(v, caption='Results'):
    if isinstance(v, dict):
        return '<dl>' + ''.join(f'<dt>{esc(k)}</dt><dd>{render(x,k)}</dd>'
                                  for k, x in v.items()) + '</dl>'
    if isinstance(v, (tuple, list)):
        if not v:
            return '<p>None</p>'
        if all(isinstance(x, dict) for x in v):
            keys = list(dict.fromkeys(k for row in v for k in row))
            heads = ''.join(f'<th scope="col">{esc(k)}</th>' for k in keys)
            rows = ''.join('<tr>' + ''.join('<td>' + render(row.get(k, '')) + '</td>'
                                              for k in keys) + '</tr>' for row in v)
            return (f'<div tabindex="0" class="scroll" role="region" aria-label="{esc(caption)}">'
                    f'<table aria-label="{esc(caption)}"><thead><tr>{heads}</tr></thead>'
                    f'<tbody>{rows}</tbody></table></div>')
        return '<ol>' + ''.join(f'<li>{render(x)}</li>' for x in v) + '</ol>'
    return '<pre>' + esc(v if v is not None else 'Unavailable') + '</pre>'


def diagram(result):
    if 'Map' in result:
        m = result['Map']
        path = m['path']
        pairs = {frozenset(ab) for ab in zip(path, path[1:])}
        parts = ['<svg viewBox="-56 -55 632 370" role="img" aria-label="Fictional campus. Route: '
                 + esc(' to '.join(path) or 'unreachable') + '">']
        for a, b in m['edges']:
            x, y = m['nodes'][a]
            u, v = m['nodes'][b]
            style = 'stroke="#7a123b" stroke-width="6"' if frozenset((a, b)) in pairs else (
                'stroke="#706870" stroke-width="2" stroke-dasharray="5 4"')
            parts.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" {style}/>')
        for label, (x, y) in m['nodes'].items():
            parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#194c58"/>'
                         f'<text x="{x}" y="{y-14}" text-anchor="middle" stroke="white" '
                         f'stroke-width="5" paint-order="stroke" fill="#262232">{esc(label)}</text>')
        return ''.join(parts) + '</svg><p>Solid segments mark the chosen route. Dashed segments show other links.</p>'
    if result.get('Timeline'):
        spans = result['Timeline']
        width = max(820, len(spans)*68)
        unit = width / max(1, spans[-1]['end'])
        parts = [f'<div tabindex="0" class="scroll" role="region" aria-label="Schedule"><svg '
                 f'style="min-width:{width+50}px" viewBox="-10 0 {width+50} 90" role="img" '
                 'aria-label="Scheduling timeline. Each interval appears in the table below.">']
        for i, row in enumerate(spans):
            start, end = row['start'], row['end']
            x, w = start*unit, (end-start)*unit
            fill = ('#681639', '#175663')[i % 2]
            parts.append(f'<rect x="{x}" y="8" width="{w}" height="45" fill="{fill}"/>')
            if w > 40:
                parts.append(f'<text x="{x+w/2}" y="37" text-anchor="middle" fill="white">{esc(row["process"])}</text>')
            if w > 28:
                parts.append(f'<text x="{x}" y="76">{start}</text>')
        return ''.join(parts) + f'<text x="{width}" y="76">{spans[-1]["end"]}</text></svg></div>'
    return ''


def application(lab, api, number, initial):
    secret = secrets.token_urlsafe(24)
    guard = Lock()
    samples = [initial] + list(lab.PROMPTS)
    question = json.loads(Path(lab.__file__).with_name('lesson.json').read_text('utf-8'))['question']
    image = ''
    if number in ('06', '13'):
        data = base64.b64encode(Path(__file__).with_name('shared').joinpath('dialog.png').read_bytes()).decode()
        image = (f'<details><summary>Inspect the sample screenshot</summary><img alt="Save changes? '
                 f'Your draft has unsaved changes. Buttons from left to right: Cancel, Save." src="data:image/png;base64,{data}"></details>')
    labels = {
        '01': ['Second hint with history', 'Third hint with a second bug', 'Syntax error'],
        '02': ['Classroom outage', 'Vague request', 'Strict print threshold', 'Library request'],
        '04': ['Open seats by course', 'Enrollments by term', 'Inspect a flawed SQL query'],
        '12': ['Explain FIFO', 'Queue boundary test', 'Read the dialog', 'Automatic routing', 'Two chat turns'],
    }
    names = ['Default'] + labels.get(number, list(lab.PROMPTS))
    nav = ''.join(f'<a href="/?sample={i}">{esc(label)}</a>' for i, label in enumerate(names))
    mode = 'Live SIU gateway' if api else 'Offline practice'
    title = f'Lab {number} · {esc(lab.TITLE)}'

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def valid(self):
            return self.headers.get('Host') == '127.0.0.1:' + str(self.server.server_port)

        def page(self, text, output=''):
            rows = min(20, max(4, text.count('\n') + 2))
            caution = ('This submission sends data to SIU and uses your key budget. Use fictional data.'
                       if api else 'Practice mode uses local examples. No gateway requests are sent.')
            source = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style>
<header>SIU School of Computing <span>{mode}</span></header><main>
<h1>{title}</h1><p class="question">{esc(question)}</p>{image}
<form method="post" action="/run#results">
<label for="entry">{esc(lab.LABEL)}</label><input type="hidden" name="token" value="{secret}">
<textarea id="entry" name="text" rows="{rows}" required maxlength="8000">{esc(text)}</textarea>
<details><summary>Load a sample input</summary><nav aria-label="Sample inputs">{nav}</nav></details>
<p>{caution}</p><button>Run experiment</button></form>
<section id="results">{output}</section><footer>AI Gateway Labs. Stop with Ctrl+C in the terminal.</footer></main></html>"""
            body = source.encode()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Security-Policy',
                             "default-src 'none'; img-src data:; style-src 'unsafe-inline'; frame-ancestors 'none'; form-action 'self'; base-uri 'none'")
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if not self.valid() or self.path.split('?')[0] != '/':
                return self.send_error(404)
            try:
                i = int(parse_qs(self.path.partition('?')[2]).get('sample', ['0'])[0])
                if i < 0:
                    raise ValueError()
                self.page(samples[i])
            except (ValueError, IndexError):
                self.send_error(400)

        def do_POST(self):
            origin = self.headers.get('Origin', 'http://' + self.headers.get('Host',''))
            if not self.valid() or self.path != '/run' or origin != 'http://' + self.headers.get('Host',''):
                return self.send_error(403)
            n = self.headers.get('Content-Length', '')
            if not n.isdigit() or len(n) > 6 or int(n) > 100000:
                return self.send_error(413)
            fields = parse_qs(self.rfile.read(int(n)).decode('utf8','replace'))
            if fields.get('token') != [secret]:
                return self.send_error(403)
            text = fields.get('text', [''])[0].replace('\r\n', '\n')
            if not text or len(text)>8000:
                return self.send_error(400)
            if not guard.acquire(False):
                return self.send_error(409, 'Wait for the current request.')
            try:
                before = len(api.calls) if api else 0
                result = lab.run(api, text)
                out = '<h2>Experiment results</h2>' + diagram(result)
                for k, v in result.items():
                    if k != 'Map':
                        out += f'<h3>{esc(k)}</h3>' + render(v, k)
                if api:
                    out += '<h3>Gateway calls</h3>' + render(api.calls[before:], 'Gateway calls')
            except (ValueError, GatewayError) as e:
                out = '<h2>Check your input or connection</h2>' + render(str(e))
            except Exception:
                out = '<h2>Unexpected response</h2><p>Try the default example in the terminal.</p>'
            finally:
                guard.release()
            self.page(text, out)
    return ThreadingHTTPServer(('127.0.0.1', 0), Handler)


def serve(lab, api, number, text):
    with application(lab, api, number, text) as server:
        print(f'Open http://127.0.0.1:{server.server_port}/ in your browser. Ctrl+C stops the lab.', flush=True)
        server.serve_forever()
