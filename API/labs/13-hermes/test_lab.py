import json
import unittest
from lab import gate, run, buttons


class GuiTest(unittest.TestCase):
    def test_both_actions(self):
        self.assertEqual(run(None, 'save')['After'], 'Mock draft saved')
        self.assertEqual(run(None, 'cancel')['After'], 'Mock edit resumed')

    def test_changed_controls(self):
        for case in ['stale', 'missing', 'duplicate']:
            self.assertEqual(run(None, 'cancel ' + case)['After'], 'No change')

    def test_reject_unknown_input(self):
        with self.assertRaises(ValueError):
            run(None, 'open browser')

    def test_wrong_tool(self):
        for proposal in ([], None, [{}], [{'type': 'function', 'function': {'name': 'other'}}]):
            self.assertTrue(gate(proposal, 'Save', buttons(), 1).startswith('Stop'))

    def test_malformed_or_wrong_target(self):
        for args in ({}, {'action': 'click', 'element': 11}, {'action': 'click', 'element': True},
                     {'action': 'click', 'coordinate': [880, 807]}, {'action': 'write', 'element': 17},
                     {'action': 'click', 'element': 17, 'text': 'x'}):
            calls = [{'type': 'function', 'function':
                      {'name': 'computer_use', 'arguments': json.dumps(args)}}]
            self.assertTrue(gate(calls, 'Save', buttons(), 1).startswith('Stop'))

    def test_live_contract_no_action(self):
        class Stub:
            def propose(self, prompt, image, tools):
                assert image[:4] == b'\x89PNG' and tools[0]['function']['name'] == 'computer_use'
                return [{'type': 'function', 'function': {'name': 'computer_use',
                        'arguments': '{"action":"click","element":17}'}}]
        self.assertEqual(run(Stub(), 'cancel')['After'], 'No change')
        self.assertEqual(run(Stub(), 'save')['After'], 'Mock draft saved')
