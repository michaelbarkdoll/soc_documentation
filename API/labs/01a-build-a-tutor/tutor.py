"""Run Lab 1A on this computer. No package installation is necessary."""
import argparse
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import secrets
import sys
import threading
import unittest
from urllib.parse import parse_qs

if sys.version_info < (3, 10):
    raise SystemExit('Use Python 3.10 or newer.')

from studio import PracticeCoach, Studio
from view import render


def application(app):
    """Single-learner loopback server. A new process creates a new session."""
    token = secrets.token_urlsafe(24)
    lock = threading.Lock()
    pages = {f'/?task={key}': key for key in app.work}
    pages['/'] = 'scores'

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def end_headers(self):
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'none'; style-src "
                             "'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
            super().end_headers()

        def expected_host(self):
            return '127.0.0.1:' + str(self.server.server_port)

        def do_GET(self):
            if self.headers.get('Host') != self.expected_host() or self.path not in pages:
                return self.send_error(404)
            with lock:
                response = render(app, pages[self.path], token).encode('utf8')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(response)))
            self.end_headers()
            self.wfile.write(response)

        def do_POST(self):
            origin = 'http://' + self.expected_host()
            if (self.path != '/act' or self.headers.get('Host') != self.expected_host()
                    or self.headers.get('Origin', origin) != origin):
                return self.send_error(403)
            size = self.headers.get('Content-Length', '')
            if not size.isdecimal() or len(size) > 5 or int(size) > 26000:
                return self.send_error(413)
            if self.headers.get_content_type() != 'application/x-www-form-urlencoded':
                return self.send_error(415)
            try:
                pairs = parse_qs(self.rfile.read(int(size)).decode('utf8'), keep_blank_values=True,
                                 max_num_fields=6, strict_parsing=True, errors='strict')
            except (UnicodeError, ValueError):
                return self.send_error(400)
            if pairs.get('token') != [token]:
                return self.send_error(403)
            names = {'task', 'action', 'code', 'token', 'question', 'version'}
            if set(pairs) != names or any(len(v) != 1 for v in pairs.values()):
                return self.send_error(400)
            form = {k: v[0] for k, v in pairs.items()}
            task, action = form['task'], form['action']
            if task not in app.work or action not in ('check', 'ask', 'reset'):
                return self.send_error(400)
            code = form['code'].replace('\r\n', '\n')
            if len(code) > 1800 or len(form['question']) > 220:
                return self.send_error(413)
            if not lock.acquire(False):
                return self.send_error(409, 'Wait for the current request. Then reload the page.')
            try:
                if form['version'] != str(app.work[task].version):
                    return self.send_error(409, 'This exercise changed. Reload its current page.')
                app.submit(task, action, code, form['question'])
                target = '#coaching' if action == 'ask' else ''
                if app.work[task].message:
                    target = '#warning'
            except Exception:
                return self.send_error(500, 'Check your student.py functions and restart the tutor.')
            finally:
                lock.release()
            self.send_response(303)
            self.send_header('Location', f'/?task={task}{target}')
            self.send_header('Content-Length', '0')
            self.end_headers()

    return ThreadingHTTPServer(('127.0.0.1', 0), Handler)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    providers = parser.add_mutually_exclusive_group()
    providers.add_argument('--live', action='store_true', help='Enable Qwen4 for Ask for a hint')
    providers.add_argument('--simulate', action='store_true',
                           help='Test a fabricated hint locally in your completed build')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--test', action='store_true', help='Run the offline demo tests')
    group.add_argument('--check', choices=['1', '2', '3'], help='Check one stage of student.py')
    group.add_argument('--build', action='store_true', help='Check all stages and run your version')
    args = parser.parse_args()
    if (args.test or args.check) and args.live:
        parser.error('Checks run offline. Omit --live.')
    if args.simulate and not args.build:
        parser.error('Use --simulate with --build after finishing the three stages.')
    if args.test:
        suite = unittest.defaultTestLoader.discover(str(Path(__file__).parent), 'test_tutor.py')
        return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
    policy = api = None
    if args.build or args.check:
        import milestones
        import student
        for stage in ([int(args.check)] if args.check else [1, 2, 3]):
            if not milestones.check(stage, student):
                return 1
        if args.check:
            return 0
        policy = student
    if args.simulate:
        api = PracticeCoach()
    if args.live:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
        try:
            from gateway import Gateway, GatewayError, read_key
        except ImportError:
            raise SystemExit('Keep the parent API/labs folder with gateway.py for live mode.')
        print('Ask for a hint sends selected evidence and conversation to SIU. Use fictional data.')
        try:
            api = Gateway(read_key())
        except GatewayError as error:
            raise SystemExit(str(error)) from None
    with application(Studio(policy, api)) as server:
        print(f'Open http://127.0.0.1:{server.server_port}/ in your browser. '
              'Press Ctrl+C in this terminal to stop.', flush=True)
        server.serve_forever()
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print('\nTutor stopped.')
