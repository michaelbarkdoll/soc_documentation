"""Run real, inactive workflows in an isolated n8n profile. No SIU requests by default."""
import argparse
from collections import Counter
from contextlib import contextmanager
from copy import deepcopy
import getpass
from http.client import HTTPSConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import runpy
import socket
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Lock, Thread
import warnings

import desk
from studio import LABS, PIN, check_runtime, environment, executable, import_set

HOST = 'https://api.cs.siu.edu'
LOCAL = 'http://127.0.0.1:8765'
ROUTES = {'/v1/models': None, '/v1/chat/completions': 'Qwen4-35B-A3B-128K',
          '/v1/decisions': 'D3-Nano', '/v1/embeddings': 'Qwen3-Embedding-4B',
          '/v1/rerank': 'Qwen3-Reranker-4B'}
MOCK = {'name': 'Series 2 test marker', 'id': 'SIU2TestIdentity'}
_key = None


def forward(route, body):
    """The key stays in this Python process. No redirect or retry."""
    global _key
    if _key is None:
        _key = os.environ.get('SIU_AI_KEY', '').strip()
        if not _key:
            if not sys.stdin.isatty():
                raise ValueError('Set SIU_AI_KEY or use an interactive console.')
            with warnings.catch_warnings():
                warnings.simplefilter('error', getpass.GetPassWarning)
                _key = getpass.getpass('Private SIU_AI_KEY (hidden): ').strip()
        if not _key or ' ' in _key or not _key.isprintable() or not _key.isascii():
            raise ValueError('Use a single SIU key.')
    client = HTTPSConnection('api.cs.siu.edu', timeout=110)
    try:
        client.request('GET' if body is None else 'POST', route,
                       None if body is None else json.dumps(body), {
                           'Authorization': 'Bearer '+_key, 'Content-Type': 'application/json'})
        response = client.getresponse()
        if response.status != 200:
            print(f'SIU {route} HTTP {response.status}. Check access and model settings.', flush=True)
            raise ValueError('SIU request failed.')
        raw = response.read()
        if _key.encode() in raw:
            raise ValueError('Unexpected response.')
        return json.loads(raw)
    finally:
        client.close()


class Relay(BaseHTTPRequestHandler):
    """Limit each test to its expected model calls. Never log requests or responses."""
    def log_message(self, *_):
        pass

    def handle_request(self):
        try:
            if self.headers.get('Host') != f'127.0.0.1:{self.server.server_port}' or self.headers.get('Origin'):
                raise ValueError()
            if self.headers.get('X-S02-Run') != 'synthetic' or self.headers.get('Authorization'):
                raise ValueError()
            if self.path not in ROUTES:
                raise ValueError()
            size = int(self.headers.get('Content-Length', '0'))
            if self.command == 'POST' and 0 < size < 64000:
                body = json.loads(self.rfile.read(size))
                if not ROUTES[self.path] or body.get('model') != ROUTES[self.path]:
                    raise ValueError()
            elif self.command == 'GET' and self.path == '/v1/models':
                body = None
            else:
                raise ValueError()
            with self.server.lock:
                if self.server.allowed[self.path] <= 0:
                    raise ValueError()
                self.server.allowed[self.path] -= 1
                data = forward(self.path, body)
                self.server.received.append(self.path)
            out = json.dumps(data).encode('utf8')
            self.send_response(200)
            self.send_header('Content-Type','application/json')
            self.send_header('Content-Length',str(len(out)))
            self.end_headers()
            self.wfile.write(out)
        except Exception as exc:
            self.server.errors.append(type(exc).__name__)
            self.send_error(502, 'Test relay refused the call or SIU was unavailable.')

    do_GET = do_POST = handle_request


@contextmanager
def background(server):
    with server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            yield server
        finally:
            server.shutdown()
            worker.join()


def free_port():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        return sock.getsockname()[1]


def read_lab(number, filename='solved.json'):
    text = (LABS[number]/filename).read_text(encoding='utf8')
    assert not re.search(r'Bearer\s+\S{6}|sk-[A-Za-z0-9_-]{16}|instructor-keys', text, re.I)
    doc = json.loads(text)
    assert doc['active'] is False and not doc.get('pinData')
    assert re.fullmatch(r'[A-Za-z0-9]{16}', doc['id'])
    nodes = {node['name']: node for node in doc['nodes']}
    assert len(nodes) == len(doc['nodes']) and 'Result' in nodes
    assert any(n['type'].endswith('.manualTrigger') for n in nodes.values())
    flags = nodes['Settings']['parameters']['assignments']['assignments']
    assert {f['name']: f['value'] for f in flags if f['name'] in ('live','fault')} == {'live':False,'fault':False}
    for name, node in nodes.items():
        assert not node.get('credentials') and not node.get('webhookId', '').startswith('http')
        assert node['type'].startswith('n8n-nodes-base.')
        if node['type'].endswith('.httpRequest'):
            p = node['parameters']
            url = p['url']
            if url.startswith(HOST+'/'):
                assert url[len(HOST):] in ROUTES
                assert p['authentication'] == 'genericCredentialType' and p['genericAuthType'] == 'httpHeaderAuth'
            else:
                assert url in {LOCAL+'/tickets.csv', LOCAL+'/state?lab=10', LOCAL+'/review'}
    for name, outputs in doc['connections'].items():
        assert name in nodes
        for branch in outputs['main']:
            for edge in branch:
                assert edge['node'] in nodes
    return doc


def configure(source, case, desk_port, relay_port):
    flow = deepcopy(source)
    if case != 'starter':
        flow['id'] = flow['id'][:-1]+{'offline':'O','fault':'F','live':'L'}[case]
        flow['name'] += ' '+case
    routes = []
    for node in flow['nodes']:
        p = node['parameters']
        if node['name'] == 'Settings':
            for flag in p['assignments']['assignments']:
                if flag['name'] in ('live','fault'):
                    flag['value'] = flag['name'] == case
        if not node['type'].endswith('.httpRequest'):
            continue
        if p['url'].startswith(LOCAL+'/'):
            p['url'] = p['url'].replace(LOCAL, f'http://127.0.0.1:{desk_port}', 1)
        else:
            route = p['url'][len(HOST):]
            p['url'] = f'http://127.0.0.1:{relay_port}'+route
            if case == 'live':
                node['credentials'] = {'httpHeaderAuth': MOCK}
                routes.append(route)
    return flow, routes


def result(text):
    for pos in re.finditer(r'(?m)^\{\s*"data"\s*:', text):
        try:
            data = json.JSONDecoder().raw_decode(text[pos.start():])[0]
        except ValueError:
            continue
        run = data['data']['resultData']
        if not data.get('finished') or data.get('status') != 'success' or run.get('error'):
            msg = run.get('error') or {}
            raise RuntimeError(f"{run.get('lastNodeExecuted')}: {str(msg.get('message','unfinished'))[:220]}")
        assert run['lastNodeExecuted'] == 'Result'
        items = run['runData']['Result'][-1]['data']['main'][0]
        assert len(items) == 1
        return items[0]['json'], list(run['runData'])
    raise RuntimeError('No completed n8n execution. Verify Node, import, free memory and the task runner.')


def marker(folder, env):
    # A public test marker exercises Header Auth. It has no permissions or SIU value.
    path = folder / 'marker.json'
    path.write_text(json.dumps([dict(**MOCK, type='httpHeaderAuth',
                        data={'name':'X-S02-Run','value':'synthetic'})]), encoding='utf8')
    r = subprocess.run(executable()+['import:credentials','--input='+str(path)], env=env,
                       capture_output=True, encoding='utf8', errors='replace', timeout=240)
    if r.returncode or 'successfully imported' not in r.stdout.lower():
        raise RuntimeError('Could not import the harmless test marker.')


def run(selected, cases, folder):
    env = environment(folder, free_port(), free_port())
    check_runtime(env)
    with background(desk.serve(folder/'reviews.sqlite3', 0)) as local, \
            background(ThreadingHTTPServer(('127.0.0.1',0), Relay)) as proxy:
        proxy.lock = Lock()
        proxy.allowed, proxy.errors, proxy.received = Counter(), [], []
        jobs = []
        flows = []
        for number in selected:
            starter, solved = read_lab(number, 'starter.json'), read_lab(number)
            assert starter['nodes'] != solved['nodes'] and starter['id'] != solved['id']
            for case in cases:
                flow, routes = configure(starter if case == 'starter' else solved, case,
                                         local.server_port, proxy.server_port)
                flows.append(flow)
                jobs.append((number, case, flow['id'], routes))
                if number == '10' and case == 'offline':
                    jobs.append((number, 'replay', flow['id'], []))
        assert len({w['id'] for w in flows}) == len(flows)
        if 'live' in cases:
            marker(folder, env)
        import_set(env, flows, folder/'workflows.json')
        failures = []
        for number, case, wid, routes in jobs:
            if number in desk.LABS and case != 'replay':
                local.desk.reset(number)
            proxy.allowed, proxy.errors, proxy.received = Counter(routes), [], []
            try:
                attempt = subprocess.run(executable()+['execute','--id='+wid,'--rawOutput'],
                                         env=env, capture_output=True, encoding='utf8', errors='replace',
                                         timeout=360)
                item, path = result(attempt.stdout)
                assert attempt.returncode == 0
                assert not proxy.errors and Counter(proxy.received) == Counter(routes)
                assert bool(routes) == (case == 'live')
                if case != 'starter':
                    runpy.run_path(str(LABS[number]/'tests'/'check.py'))['check'](item,case)
                if number == '10' and case in ('offline','replay','live'):
                    state = local.desk.state('10')
                    assert state['drafts'] == 4 and state['outbox_ids'] == ['T101','T102','T103']
                    if case == 'replay':
                        assert first == state
                    else:
                        first = state
                print('PASS',number,case,len(path),'nodes',','.join(proxy.received) or 'no SIU',flush=True)
            except Exception as exc:
                failures.append(number+' '+case)
                print('FAIL',number,case,type(exc).__name__,str(exc)[:245],proxy.errors,
                      ','.join(proxy.received),flush=True)
            finally:
                proxy.allowed.clear()
        if failures:
            raise SystemExit('Failed: '+', '.join(failures))
        print(f'Passed {len(jobs)} n8n executions. All temporary profiles will be removed.')


def main():
    if not __debug__:
        raise SystemExit('Run without -O so checks stay enabled.')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--lab', choices=list(LABS), nargs='+')
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument('--case', choices=['offline','fault','live','starter'])
    mode.add_argument('--live', action='store_true', help='Also run one synthetic live task per lab.')
    args = ap.parse_args()
    cases = [args.case] if args.case else ['offline','fault']+(['live'] if args.live else [])
    with TemporaryDirectory(prefix='s02-') as temp:
        run(args.lab or sorted(LABS), cases, Path(temp))


if __name__ == '__main__':
    main()
