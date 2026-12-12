"""Regression checks for the no-code exercise, including its embedded dataset."""
from pathlib import Path
import re
import unittest

import lab


class FakeGateway:
    def __init__(self, answer):
        self.reply, self.requests = answer, []

    def chat(self, prompt, **options):
        self.requests.append((prompt, options))
        return self.reply


class WeeklyReport(unittest.TestCase):
    def setUp(self):
        self.data = lab.DATA.read_text(encoding='utf-8-sig')
        self.report = lab.reference(self.data)

    def test_duplicates(self):
        self.assertEqual((self.report['Rows'], self.report['Unique tickets']), (21, 18))
        self.assertEqual(self.report['Repeated IDs'], ['R201', 'R207', 'R215'])

    def test_counts_by_room(self):
        self.assertEqual(self.report['By room'], [
            dict(Room='Cedar', Hardware=2, Network=1, Printing=6, Software=1, Total=10),
            dict(Room='Maple', Hardware=1, Network=2, Printing=1, Software=4, Total=8)])

    def test_daily(self):
        self.assertEqual(self.report['Busiest dates'], ['2026-11-05'])
        self.assertEqual(list(self.report['Per day'].values()), [3, 3, 2, 4, 3, 2, 1])

    def test_same_description_different_ids(self):
        self.assertEqual(self.report['Leading groups'][0]['Ticket IDs'],
                         ['R201', 'R203', 'R206', 'R210', 'R214', 'R218'])

    def test_conflicting_copy(self):
        with self.assertRaisesRegex(ValueError, 'Conflicting'):
            lab.reference(self.data + '\nR201,2026-11-02,Cedar,Network,Changed\n')

    def test_no_rows_or_missing_data(self):
        for data in ('', 'a,b\n1,2', self.data.replace('2026-11-02', 'not-a-date')):
            with self.assertRaises(ValueError):
                lab.reference(data)

    def test_offline(self):
        for name in ('tally', 'report', 'audit'):
            output = lab.run(None, name)
            self.assertEqual(output['Independent tally'], self.report)
            self.assertNotIn('Qwen4 draft for review', output)

    def test_only_fixture_is_sent(self):
        api = FakeGateway('example')
        with self.assertRaises(ValueError):
            lab.run(api, 'report plus untrusted text')
        self.assertEqual(api.requests, [])
        lab.run(api, 'tally')
        self.assertEqual(api.requests[0][0], lab.QUESTIONS['tally'] + '\n\n' + self.data)
        self.assertEqual(api.requests[0][1]['effort'], 'low')

    def test_citation_controls(self):
        for response, expected in [('R201 and R203', True), ('r201 R201', False),
                                   ('R201 R202', False), ('R201 R218 R999', False)]:
            check = lab.run(FakeGateway(response), 'report')['Citation check']
            self.assertEqual(list(check.values())[-1], expected)

    def test_offline_fixture_matches(self):
        page = Path(__file__).with_name('practice.html').read_text(encoding='utf-8')
        embedded = re.search(r'<script id="sample" type="text/plain">(.*?)</script>', page, re.S)
        self.assertEqual(embedded[1].strip(), self.data.strip())
        self.assertIn("default-src 'none'", page)
        self.assertNotRegex(page, r'(?i)https?://|fetch\(|XMLHttpRequest|WebSocket')
        self.assertIn('weekly-report.md', page)


if __name__ == '__main__':
    unittest.main()
