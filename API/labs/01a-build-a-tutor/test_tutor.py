"""Offline, synthetic tests. No student implementation or API key required."""
from contextlib import contextmanager, redirect_stdout
from dataclasses import replace
from io import StringIO
import json
import re
import threading
import unittest
from unittest.mock import Mock
from urllib import error, parse, request

from milestones import check
from studio import EXERCISES, PracticeCoach, Studio, check_program, is_question
from tutor import application
from view import render


class DemoTests(unittest.TestCase):
    def setUp(self):
        self.app = Studio()
        self.w = self.app.work['scores']
        self.starter = self.w.program

    def test_01_first_failure(self):
        self.app.submit('scores', 'check', self.starter)
        self.assertEqual((self.w.passed, self.w.focus), (3, 2))
        self.assertEqual(self.w.rows[2]['trace'], [(70, 0, False, 0)])
        self.assertIn('3/6 passed', render(self.app))

    def test_02_each_starter(self):
        counts = {}
        for key, item in self.app.work.items():
            self.app.submit(key, 'check', item.program)
            counts[key] = item.passed
            self.assertIsNotNone(item.focus)
        self.assertEqual(counts, {'scores': 3, 'cold': 4, 'stock': 2})

    def test_03_completion_and_reset(self):
        # Use a different exercise contract to test the completion state.
        self.w.exercise = replace(self.w.exercise, rule='Count scores over 70.',
            cases=(([], 0), ([70], 0), ([51], 0), ([72], 1), ([71, 71], 2), ([80, 60], 1)))
        self.app.submit('scores', 'check', self.starter)
        self.assertEqual(self.w.passed, 6)
        self.assertIsNone(self.w.focus)
        self.assertIn('1 of 3 complete', render(self.app, 'cold'))
        self.app.submit('scores', 'reset', self.starter)
        self.assertEqual(self.app.work['scores'].program, self.starter)
        self.assertIn('1 of 3 complete', render(self.app))

    def test_04_reject_unsupported_programs(self):
        for code in ['', 'pass', self.starter + '\nprint(10)',
                     self.starter.replace('> 70', '> len(scores)'),
                     self.starter.replace('> 70', 'in [70]'),
                     self.starter.replace('> 70', '> False'),
                     self.starter.replace('+= 1', '+= 101'),
                     self.starter.replace('total = 0', 'total = 1'),
                     self.starter.replace('score > 70:', 'score > 70'),
                     self.starter.replace('return total', 'return other')]:
            with self.subTest(code=code), self.assertRaises(ValueError):
                check_program(EXERCISES['scores'], code)

    def test_05_html_escaping(self):
        self.app.submit('scores', 'check', self.starter + '\n# <b>example</b>')
        self.app.submit('scores', 'ask', self.w.program, '<b>lesson</b>')
        doc = render(self.app)
        self.assertIn('&lt;b&gt;example&lt;/b&gt;', doc)
        self.assertIn('&lt;b&gt;lesson&lt;/b&gt;', doc)
        self.assertNotIn('<b>', doc)

    def test_06_history_is_bounded_and_separate(self):
        self.app.submit('scores', 'check', self.starter)
        for _ in range(4):
            self.app.submit('scores', 'ask', self.starter)
        self.assertEqual([turn['level'] for turn in self.w.turns], [1, 2, 3, 3])
        for _ in range(5):
            self.app.submit('scores', 'ask', self.starter)
        self.assertEqual(len(self.w.turns), 5)
        self.assertEqual(self.app.work['cold'].turns, [])

    def test_07_api_gets_selected_evidence_only(self):
        self.app.api = Mock()
        self.app.api.chat.return_value = 'How does the count change for this score?'
        source = self.starter + '\n# local marker'
        self.app.submit('scores', 'check', source)
        self.app.api.chat.assert_not_called()
        for _ in range(4):
            self.app.submit('scores', 'ask', source, 'Which input should I trace?')
        self.assertEqual(self.app.api.chat.call_count, 4)
        prompt = self.app.api.chat.call_args.args[0]
        self.assertNotIn('local marker', prompt)
        self.assertNotIn('count_passes', prompt)
        self.assertEqual(json.loads(prompt)['example']['values'], [70])
        self.assertEqual(len(json.loads(prompt)['previous_turns']), 2)
        self.assertEqual(self.app.api.chat.call_args.kwargs['effort'], 'low')
        self.assertEqual(self.w.turns[-1]['source'], 'Qwen4')

    def test_08_edit_before_ask(self):
        self.app.api = Mock()
        self.app.submit('scores', 'check', self.starter)
        self.app.submit('scores', 'ask', self.starter + '\n# edit')
        self.assertIn('Run checks', self.w.message)
        self.assertFalse(self.w.rows)
        self.app.api.chat.assert_not_called()

    def test_09_api_failure_is_local(self):
        self.app.api = Mock()
        self.app.api.chat.side_effect = RuntimeError('provider diagnostic')
        self.app.submit('scores', 'check', self.starter)
        self.app.submit('scores', 'ask', self.starter)
        self.assertIn('Offline fallback', self.w.turns[-1]['source'])
        self.assertNotIn('provider diagnostic', render(self.app))

    def test_10_format_filter(self):
        for value in ['Try a condition.', 'What about x > y?', 'Why? What now?',
                      'Try changing\none line?', 'What ' * 35 + 'next?']:
            self.assertFalse(is_question(value))
        self.assertTrue(is_question('Which score should you check?'))

    def test_11_staged_policy_is_used(self):
        self.app.policy = Mock()
        self.app.policy.select_focus.return_value = 4
        self.app.policy.choose_level.return_value = 2
        self.app.policy.numbers_ok.return_value = False
        self.app.api = Mock()
        self.app.api.chat.return_value = 'What happens for the score 999?'
        self.app.submit('scores', 'check', self.starter)
        self.app.submit('scores', 'ask', self.starter)
        last = self.w.turns[-1]
        self.assertEqual(last['case'], '[70, 70, 100]')
        self.assertEqual(last['level'], 2)
        self.assertIn('unsupported number', last['source'])
        self.assertNotIn(999, self.app.policy.numbers_ok.call_args.args[1])
        self.assertNotIn('999', last['hint'])

    def test_12_credential_like_question(self):
        self.app.api = Mock()
        self.app.submit('scores', 'check', self.starter)
        self.app.submit('scores', 'ask', self.starter, 'API key is an example')
        self.app.api.chat.assert_not_called()
        self.assertIn('credentials', self.w.message)

    def test_13_unfinished_build(self):
        with redirect_stdout(StringIO()):
            self.assertFalse(check(1, Mock(select_focus=Mock(side_effect=NotImplementedError))))

    def test_16_local_simulation(self):
        self.app.api = PracticeCoach()
        self.app.policy = Mock()
        self.app.policy.select_focus.return_value = 4
        self.app.policy.choose_level.side_effect = [1, 2]
        self.app.policy.numbers_ok.side_effect = [False, True]
        self.app.submit('scores', 'check', self.starter)
        self.app.submit('scores', 'ask', self.starter)
        self.assertIn('unsupported number', self.w.turns[-1]['source'])
        self.app.submit('scores', 'ask', self.starter)
        self.assertEqual(self.w.turns[-1]['source'], 'Local simulation')
        self.assertNotIn('SIU gateway', render(self.app))
        extension = self.app.api.chat(json.dumps({'example': None, 'hint_level': 1}))
        self.assertTrue(is_question(extension))
        self.assertNotIn('trace', extension)


@contextmanager
def local_app():
    with application(Studio()) as server:
        loop = threading.Thread(target=server.serve_forever,
                                kwargs={'poll_interval': 0.01}, daemon=True)
        loop.start()
        try:
            yield f'http://127.0.0.1:{server.server_port}'
        finally:
            server.shutdown()
            loop.join()


class BrowserFlowTests(unittest.TestCase):
    def test_14_forms(self):
        client = request.build_opener(request.ProxyHandler({}))
        with local_app() as host:
            for key, task in EXERCISES.items():
                with client.open(host + '/?task=' + key, timeout=3) as res:
                    page = res.read().decode()
                    self.assertEqual(res.headers['Cache-Control'], 'no-store')
                    self.assertIn(task.title, page)
                token = re.search(r'name="token" value="([^"]+)"', page)[1]
                for version, action in enumerate(['check', 'ask', 'reset']):
                    body = parse.urlencode(dict(task=key, action=action, token=token,
                                                code=task.starter(), version=version,
                                                question='Which case?')).encode()
                    with client.open(host + '/act', data=body, timeout=3) as resp:
                        output = resp.read().decode()
                    self.assertIn({'check': '/6 passed', 'ask': 'Level 1',
                                   'reset': 'Predict first'}[action], output)
                with self.assertRaises(error.HTTPError) as duplicate:
                    client.open(host + '/act', data=body, timeout=3)
                self.assertEqual(duplicate.exception.code, 409)

    def test_15_requests_need_local_form(self):
        client = request.build_opener(request.ProxyHandler({}))
        with local_app() as host:
            for extra in [{}, {'Origin': 'https://example.invalid'}]:
                req = request.Request(host + '/act', data=b'code=test', headers=extra)
                with self.assertRaises(error.HTTPError) as refusal:
                    client.open(req, timeout=3)
                self.assertEqual(refusal.exception.code, 403)


if __name__ == '__main__':
    unittest.main()
