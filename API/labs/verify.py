"""Offline acceptance suite. Run from API/labs with Python 3.10+."""
import html
import importlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import threading
from urllib import request, parse, error

from labweb import application

ROOT = Path(__file__).resolve().parent


def child(n, *argv):
    c = subprocess.run([sys.executable, '-X', 'utf8', str(ROOT/'run.py'), n, *argv],
                       cwd=ROOT, capture_output=True, timeout=60, text=True, encoding='utf8')
    if c.returncode:
        raise RuntimeError(c.stderr[-1200:])
    return c


def check(n):
    report = json.loads(child(n).stdout)
    assert report['mode']=='Offline' and report['result'] and not report['calls']
    unit = child(n, '--test')
    count = int(re.search(r'Ran (\d+) tests?', unit.stderr)[1])
    folder = next(ROOT.glob(n+'-*'))
    sys.path.insert(0, str(folder))
    sys.modules.pop('lab', None)
    lab = importlib.import_module('lab')
    sys.path.pop(0)
    samples = [lab.DEFAULT] + list(lab.PROMPTS)
    with application(lab, None, n, lab.DEFAULT) as server:
        loop = threading.Thread(target=server.serve_forever, kwargs={'poll_interval':0.05}, daemon=True)
        loop.start()
        url = f'http://127.0.0.1:{server.server_port}/'
        client = request.build_opener(request.ProxyHandler({}))
        try:
            for j, text in enumerate(samples):
                with client.open(url + '?sample='+str(j), timeout=10) as r:
                    page = r.read().decode()
                assert page.count('href="/?sample=') == len(samples)
                assert html.unescape(re.search(r'<textarea[^>]*>(.*?)</textarea>', page, re.S)[1]) == text
                token = re.search(r'name="token" value="([^"]+)"', page)[1]
                body = parse.urlencode({'token':token, 'text':text}).encode()
                with client.open(url+'run', data=body, timeout=25) as r:
                    answer = r.read().decode()
                if '<h2>Experiment results</h2>' not in answer:
                    raise RuntimeError(f'{n} sample {j} failed: ' + answer.split('id="results">')[-1][:260])
            try:
                client.open(url+'run', data=b'text=unauthorized', timeout=5)
                raise RuntimeError('Submission without token should fail.')
            except error.HTTPError as exc:
                assert exc.code==403
        finally:
            server.shutdown()
            loop.join()
    print(f'Lab {n} passed. {count} tests, {len(samples)} local web inputs, form token checked.',flush=True)
    return count, len(samples)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O for validation.')
    os.environ.pop('SIU_AI_KEY', None)
    print(sys.platform, sys.version.split()[0], flush=True)
    totals = [check(f'{i:02d}') for i in range(1,15)]
    print(f'Passed all {len(totals)} labs. Unit tests:', sum(a for a,b in totals), 'Web inputs:', sum(b for a,b in totals))
