"""Replay a GUI decision against a mock accessibility tree. No OS input is sent."""
import json
from pathlib import Path

TITLE = 'Computer use with Hermes and Holo4'
DEFAULT = 'save'
PROMPTS = ['cancel', 'save stale', 'cancel missing', 'save duplicate']
LABEL = 'Action (save or cancel) and optional condition (stale, missing, duplicate)'
IMAGE = Path(__file__).resolve().parents[1] / 'shared' / 'dialog.png'
TOOL = {'type': 'function', 'function': {
    'name': 'computer_use',
    'description': 'Propose a single click in the mock accessibility tree. Use its element number.',
    'parameters': {'type': 'object', 'properties': {
        'action': {'type': 'string', 'enum': ['click']},
        'element': {'type': 'integer', 'description': 'Visible button index'}},
        'required': ['action', 'element'], 'additionalProperties': False}}}


def buttons():
    return {11: 'Cancel', 17: 'Save'}


def gate(calls, target, tree, revision):
    # An ID is meaningful only in the capture that supplied it.
    if revision != 1:
        return 'Stop. Recapture the changed window.'
    if list(tree.values()).count(target) != 1:
        return 'Stop. The requested label is absent or ambiguous.'
    try:
        if len(calls) != 1:
            return 'Stop. Expected exactly one proposal.'
        func = calls[0]['function']
        if calls[0]['type'] != 'function' or func['name'] != 'computer_use':
            return 'Stop. Unexpected tool.'
        args = json.loads(func['arguments'])
        if not isinstance(args, dict) or set(args) != {'action', 'element'}:
            return 'Stop. Unexpected arguments.'
        if args['action'] != 'click' or type(args['element']) is not int:
            return 'Stop. Expected an indexed click.'
        if tree.get(args['element']) != target:
            return 'Stop. The selected button does not match the goal.'
    except (TypeError, KeyError, IndexError, ValueError):
        return 'Stop. Malformed proposal.'
    return 'Validated in simulation. No desktop input sent.'


def run(api, text):
    parts = text.lower().strip().split()
    if len(parts) not in (1, 2) or parts[0] not in ('save', 'cancel'):
        raise ValueError('Try save, cancel, save stale, cancel missing or save duplicate.')
    target = parts[0].title()
    condition = parts[1] if len(parts) > 1 else 'normal'
    if condition not in ('normal', 'stale', 'missing', 'duplicate'):
        raise ValueError('Choose normal, stale, missing or duplicate.')
    capture = buttons()
    index = next(i for i, name in capture.items() if name == target)
    prompt = ('Mock desktop. The screenshot has this accessibility list: [4] heading Save changes? '
              '[11] button Cancel [17] button Save. Use computer_use to propose one click on '
              + target + ' by element number only. Return the tool call. This is a simulation.')
    if api is None:
        calls = [{'type': 'function', 'function': {'name': 'computer_use',
                  'arguments': json.dumps({'action': 'click', 'element': index})}}]
    else:
        calls = api.propose(prompt, IMAGE.read_bytes(), [TOOL])
    tree, revision = capture.copy(), 1
    if condition == 'stale':
        revision += 1
    if condition == 'missing':
        del tree[index]
    if condition == 'duplicate':
        tree[25] = target
    decision = gate(calls, target, tree, revision)
    return {'Goal': target, 'Condition': condition, 'Decision': decision,
            'Snapshot': [{'Index': k, 'Label': v} for k, v in capture.items()],
            'Proposal': [c.get('function', {}) for c in calls if isinstance(c, dict)],
            'Current controls': [{'Index': k, 'Label': v} for k, v in tree.items()],
            'After': ('Mock draft saved' if target == 'Save' else 'Mock edit resumed')
            if decision.startswith('Validated') else 'No change',
            'Verification': 'This relay exercises the model contract. Use the VM exercise for Hermes itself.'}
