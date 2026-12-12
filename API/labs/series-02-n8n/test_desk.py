"""Run `python -m unittest -v test_desk` here. These tests use disposable local ledgers."""
from http.client import HTTPConnection
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import unittest

from desk import Desk, serve


def review(ticket='T102', decision='approve', lab='08'):
    return dict(lab=lab, ticket_id=ticket, decision=decision,
                draft=f'Please confirm the room for {ticket}. [F2]', citation='F2')


class DeskTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / 'test.sqlite3'
        self.desk = Desk(self.path)

    def test_reopen_and_repeat_preserves_original_draft(self):
        first = review()
        result = self.desk.review(first)
        self.assertTrue(result['created'])
        self.assertFalse(result['conflict'])
        # Reopening the database simulates restarting the local desk.
        reopened = Desk(self.path)
        replay = reopened.review(dict(first, draft='Changed wording. [F1]', citation='F1'))
        self.assertFalse(replay['created'])
        self.assertFalse(replay['conflict'])
        self.assertEqual(reopened.state('08'), dict(
            drafts=1, rejected=0, outbox=1, outbox_ids=['T102'],
            items=[dict(ticket_id='T102', decision='approve', draft=first['draft'], citation='F2')]))

    def test_conflicting_decision_cannot_change_an_earlier_review(self):
        for lab, first, second in [('08', 'reject', 'approve'), ('10', 'approve', 'reject')]:
            with self.subTest(lab=lab):
                self.desk.review(review(decision=first, lab=lab))
                before = self.desk.state(lab)
                replay = self.desk.review(review(decision=second, lab=lab))
                self.assertTrue(replay['conflict'])
                self.assertFalse(replay['created'])
                self.assertEqual(replay['decision'], first)
                self.assertEqual(self.desk.state(lab), before)

    def test_rejection_is_recorded_but_never_queued(self):
        record = review('T104', 'reject')
        self.desk.review(record)
        self.desk.review(record)
        state = self.desk.state('08')
        self.assertEqual((state['drafts'], state['rejected'], state['outbox']), (1, 1, 0))
        self.assertEqual(state['items'][0]['ticket_id'], 'T104')
        self.assertEqual(state['outbox_ids'], [])

    def test_foreign_id_or_incomplete_review_leaves_ledger_unchanged(self):
        self.desk.review(review())
        before = self.desk.state('08')
        for change in [{'ticket_id': 'T999'}, {'lab': '09'}, {'decision': 'pending'},
                       {'draft': '  '}, {'citation': ''}]:
            with self.subTest(change=change):
                with self.assertRaises(ValueError):
                    self.desk.review(dict(review('T101'), **change))
        self.assertEqual(self.desk.state('08'), before)
        self.assertEqual(self.desk.state('10')['drafts'], 0)

    def test_reset_only_affects_the_requested_lab(self):
        self.desk.review(review(lab='08'))
        self.desk.review(review(decision='reject', lab='10'))
        before = self.desk.state('10')
        with self.assertRaises(ValueError):
            self.desk.reset('09')
        self.assertEqual(self.desk.state('08')['drafts'], 1)
        self.desk.reset('08')
        reopened = Desk(self.path)
        self.assertEqual(reopened.state('08'), dict(
            items=[], drafts=0, rejected=0, outbox_ids=[], outbox=0))
        self.assertEqual(reopened.state('10'), before)

    def test_two_intakes_have_one_set_of_approvals(self):
        records = [review(ticket, 'approve', '10') for ticket in ('T103', 'T101', 'T102')]
        records.append(review('T104', 'reject', '10'))
        for run, expected_new in [(1, 4), (2, 0)]:
            with self.subTest(run=run):
                results = [self.desk.review(record) for record in records]
                self.assertEqual(sum(row['created'] for row in results), expected_new)
                self.assertFalse(any(row['conflict'] for row in results))
                state = self.desk.state('10')
                self.assertEqual((state['drafts'], state['rejected'], state['outbox']), (4, 1, 3))
                self.assertEqual(state['outbox_ids'], ['T101', 'T102', 'T103'])
                self.assertEqual([r['ticket_id'] for r in state['items']
                                  if r['decision'] == 'reject'], ['T104'])

    def test_local_http_review_and_readback(self):
        # Let the OS choose a free port so an open practice session stays untouched.
        server = serve(self.path, port=0)
        self.addCleanup(server.server_close)
        worker = Thread(target=server.serve_forever, kwargs={'poll_interval': 0.05}, daemon=True)
        worker.start()
        self.addCleanup(worker.join)
        self.addCleanup(server.shutdown)

        def request(method, path, data=None):
            client = HTTPConnection('127.0.0.1', server.server_port, timeout=5)
            try:
                body = None if data is None else json.dumps(data)
                client.request(method, path, body, {'Content-Type': 'application/json'})
                response = client.getresponse()
                return response.status, json.loads(response.read())
            finally:
                client.close()

        self.assertEqual(request('POST', '/review', review('T999'))[0], 400)
        status, result = request('POST', '/review', review('T102', 'reject'))
        self.assertEqual(status, 200)
        self.assertTrue(result['created'])
        status, state = request('GET', '/state?lab=08')
        self.assertEqual(status, 200)
        self.assertEqual(state, self.desk.state('08'))
        self.assertEqual((state['drafts'], state['outbox_ids']), (1, []))


if __name__ == '__main__':
    unittest.main()
