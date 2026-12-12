"""Local-only teaching desk. No mail client, cloud service, or API key."""
import argparse
import csv
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
from pathlib import Path
import sqlite3
from urllib.parse import urlsplit, parse_qs

ROOT = Path(__file__).resolve().parent
CSV = (ROOT / 'data' / 'tickets.csv').read_bytes()
IDS = {r['ticket_id'] for r in csv.DictReader(io.StringIO(CSV.decode('utf8')))}
HOME = Path.home() / 'siu-s02'
LABS = ('08', '10')


class Desk:
    """The outbox is a read-only view of the approved rows, never a delivery queue."""

    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(exist_ok=True, parents=True)
        with closing(sqlite3.connect(self.path)) as db:
            db.execute("""CREATE TABLE IF NOT EXISTS review (
                lab TEXT NOT NULL, ticket_id TEXT NOT NULL, draft TEXT NOT NULL,
                citation TEXT NOT NULL, decision TEXT NOT NULL CHECK(decision IN ('approve','reject')),
                PRIMARY KEY(lab,ticket_id))""")
            db.commit()

    def state(self, lab):
        if lab not in LABS:
            raise ValueError('Use lab 08 or 10')
        with closing(sqlite3.connect(self.path)) as db:
            db.row_factory = sqlite3.Row
            items = [dict(row) for row in db.execute(
                'SELECT ticket_id,decision,draft,citation FROM review WHERE lab=? ORDER BY ticket_id', (lab,))]
        approved = [r['ticket_id'] for r in items if r['decision'] == 'approve']
        return dict(items=items, drafts=len(items), rejected=len(items)-len(approved),
                    outbox_ids=approved, outbox=len(approved))

    def review(self, record):
        if not isinstance(record, dict):
            raise ValueError('Expected a review record')
        lab, ticket, draft, citation, decision = (record.get(k) for k in
            ('lab', 'ticket_id', 'draft', 'citation', 'decision'))
        if lab not in LABS or ticket not in IDS or decision not in ('approve', 'reject'):
            raise ValueError('Unknown lab, ticket or decision')
        if not all(isinstance(v, str) and v.strip() and len(v) <= 4096 for v in (draft, citation)):
            raise ValueError('Include a draft and a citation')
        with closing(sqlite3.connect(self.path)) as db, db:
            cursor = db.execute('INSERT INTO review VALUES (?,?,?,?,?) ON CONFLICT(lab,ticket_id) DO NOTHING',
                                (lab, ticket, draft, citation, decision))
            created = cursor.rowcount == 1
        status = self.state(lab)
        stored = next(row for row in status.pop('items') if row['ticket_id'] == ticket)
        return dict(**status, ticket_id=ticket, decision=stored['decision'], created=created,
                    conflict=stored['decision'] != decision)

    def reset(self, lab):
        if lab not in LABS:
            raise ValueError('Choose 08 or 10')
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('DELETE FROM review WHERE lab=?', (lab,))


class LocalRequest(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def send(self, code, data, mime='application/json'):
        if not isinstance(data, bytes):
            data = json.dumps(data, ensure_ascii=False).encode('utf8')
        self.send_response(code)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(data)

    def allowed(self):
        return (self.headers.get('Host') == f'127.0.0.1:{self.server.server_port}'
                and self.headers.get('Origin') is None and 'Authorization' not in self.headers)

    def do_GET(self):
        if not self.allowed():
            return self.send(403, {'error': 'Use the local URL without credentials.'})
        page = urlsplit(self.path)
        if self.path == '/tickets.csv':
            return self.send(200, CSV, 'text/csv')
        if page.path == '/state':
            lab = parse_qs(page.query).get('lab', [''])[0]
            if lab in LABS:
                return self.send(200, self.server.desk.state(lab))
        if self.path == '/':
            return self.send(200, {'status': 'ready', 'tickets': len(IDS),
                                   'inspect': ['/state?lab=08', '/state?lab=10']})
        return self.send(404, {'error': 'Choose /tickets.csv or /state?lab=08 or /state?lab=10'})

    def do_POST(self):
        if not self.allowed() or self.path != '/review':
            return self.send(403, {'error': 'Only local review requests are allowed.'})
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 1 <= size <= 16384 or self.headers.get_content_type() != 'application/json':
                raise ValueError()
            response = self.server.desk.review(json.loads(self.rfile.read(size)))
        except (ValueError, TypeError, KeyError):
            return self.send(400, {'error': 'Review needs lab, ticket_id, decision, draft and citation.'})
        self.send(200, response)


def serve(path, port=8765):
    httpd = ThreadingHTTPServer(('127.0.0.1', port), LocalRequest)
    httpd.desk = Desk(path)
    return httpd


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reset', choices=LABS, help='Clear one lab after confirmation, then exit.')
    args = parser.parse_args()
    db_path = HOME / 'reviews.sqlite3'
    if args.reset:
        if input(f'Clear only the fictional reviews for Lab {args.reset}? Type RESET to confirm. ') == 'RESET':
            Desk(db_path).reset(args.reset)
            print('Lab cleared. Start the desk again.')
        else:
            print('No reviews changed.')
    else:
        with serve(db_path) as server:
            print('Fictional help desk ready at http://127.0.0.1:8765/ . Press Ctrl+C to stop.', flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                print('Stopped. Your local reviews remain in ~/siu-s02/reviews.sqlite3.')
