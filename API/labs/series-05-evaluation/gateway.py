"""Minimal SIU lab client. The key stays on this process and goes only to api.cs.siu.edu."""
import base64
import getpass
import json
import os
import sys
import threading
import time
import warnings
from http.client import HTTPSConnection, HTTPException

CHAT = 'Qwen4-35B-A3B-128K'
VISION = 'Holo4-27B'


class GatewayError(RuntimeError):
    """A failure safe to show without returning headers or backend diagnostics."""


def read_key():
    value = os.environ.get('SIU_AI_KEY', '').strip()
    if not value:
        if not sys.stdin.isatty():
            raise GatewayError('For a noninteractive run, set SIU_AI_KEY first.')
        with warnings.catch_warnings():
            warnings.simplefilter('error', getpass.GetPassWarning)
            try:
                value = getpass.getpass('SIU AI key (hidden): ').strip()
            except getpass.GetPassWarning:
                raise GatewayError('Use a terminal that supports hidden input.') from None
    if not value or not value.isascii() or not value.isprintable() or ' ' in value:
        raise GatewayError('Enter a single assigned key without quotes or extra spaces.')
    return value


class Gateway:
    def __init__(self, key):
        self._key = key
        self.calls = []
        self._lock = threading.Lock()

    def models(self):
        """Verify access to the four models used in this course."""
        conn = HTTPSConnection('api.cs.siu.edu', timeout=45)
        try:
            conn.request('GET', '/v1/models', headers={'Authorization': 'Bearer ' + self._key})
            res = conn.getresponse()
            if res.status != 200:
                raise GatewayError(f'HTTP {res.status} on models. Check VPN and key.')
            available = {m['id'] for m in json.load(res)['data']}
            expected = {CHAT, 'Qwen3-Embedding-4B', 'Qwen3-Reranker-4B', 'D3-Nano'}
            if expected - available:
                raise GatewayError('Not listed for this key: ' + ', '.join(sorted(expected - available)))
            return sorted(expected)
        except (HTTPException, OSError, ValueError, KeyError, TypeError):
            raise GatewayError('Could not read the SIU model list. Check network and VPN.') from None
        finally:
            conn.close()

    def _post(self, route, body):
        with self._lock:
            start = time.monotonic()
            for attempt in range(3):
                connection = HTTPSConnection('api.cs.siu.edu', timeout=180)
                try:
                    connection.request('POST', '/v1/' + route, json.dumps(body), {
                        'Authorization': 'Bearer ' + self._key,
                        'Content-Type': 'application/json',
                    })
                    response = connection.getresponse()
                    if response.status == 429 and attempt < 2:
                        delay = response.getheader('Retry-After', '')
                        seconds = int(delay) if delay.isdigit() else (3, 8)[attempt]
                        if seconds <= 30:
                            time.sleep(max(1, seconds))
                            continue
                    if response.status != 200:
                        tip = {400: 'Check the request format and model.',
                               401: 'Check SIU_AI_KEY.', 403: 'Check access with the administrator.',
                               429: 'Let other requests finish and check the key budget.'}
                        raise GatewayError(f'HTTP {response.status} on {route}. ' +
                                           tip.get(response.status, 'Retry later with a short request.'))
                    result = json.load(response)
                    usage = result.get('usage') or {}
                    self.calls.append({'model': body['model'], 'seconds': round(time.monotonic()-start, 3),
                                       'tokens': usage.get('total_tokens')})
                    return result
                except (OSError, HTTPException):
                    raise GatewayError('Cannot reach SIU. Check network, VPN, TLS and timeout.') from None
                except ValueError:
                    raise GatewayError('Unexpected response format. Retry later.') from None
                finally:
                    connection.close()

    def _completion(self, prompt, system, effort, max_tokens, model, image, tools=None):
        messages = []
        if system:
            messages.append({'role': 'system', 'content': system})
        if image:
            data = base64.b64encode(image).decode('ascii')
            prompt = [{'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + data}},
                      {'type': 'text', 'text': prompt}]
        messages.append({'role': 'user', 'content': prompt})
        body = {'model': model, 'messages': messages, 'max_tokens': max_tokens, 'stream': False}
        if model == CHAT and effort:
            if effort not in ('low', 'high', 'xhigh'):
                raise ValueError('Qwen4 supports low, high and xhigh.')
            body['reasoning_effort'] = effort
        if tools:
            body.update(tools=tools, tool_choice='auto')
        choice = self._post('chat/completions', body)['choices'][0]
        if choice.get('finish_reason') == 'length':
            raise GatewayError('Reply hit the output limit. Shorten the question or increase max_tokens.')
        return choice['message']

    def chat(self, prompt, *, system='', effort='low', max_tokens=1200, model=CHAT, image=None):
        answer = self._completion(prompt, system, effort, max_tokens, model, image).get('content')
        if not answer or not answer.strip():
            raise GatewayError('The gateway returned no answer text.')
        return answer.strip()

    def propose(self, prompt, image, tools):
        """Return a proposed function call. The client never executes it."""
        message = self._completion(prompt, '', None, 1024, VISION, image, tools)
        return message.get('tool_calls') or []

    def embed(self, texts):
        rows = self._post('embeddings', {'model': 'Qwen3-Embedding-4B', 'input': texts})['data']
        rows.sort(key=lambda r: r['index'])
        if [row['index'] for row in rows] != list(range(len(texts))):
            raise GatewayError('Embedding indices do not match the inputs.')
        return [row['embedding'] for row in rows]

    def rerank(self, query, documents):
        rows = self._post('rerank', {'model': 'Qwen3-Reranker-4B', 'query': query,
                                     'documents': documents, 'top_n': len(documents)})['results']
        return sorted(((r['index'], r['relevance_score']) for r in rows), key=lambda x: -x[1])

    def decide(self, payload):
        return self._post('decisions', {**payload, 'model': 'D3-Nano'})
