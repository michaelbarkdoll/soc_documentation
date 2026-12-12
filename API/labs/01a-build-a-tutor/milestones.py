"""Visible acceptance examples for the three student-designed tutor policies."""
from copy import deepcopy


def rows(*pairs):
    return [{'expected': x, 'actual': y} for x, y in pairs]


def history(*pairs):
    return [{'case': case, 'level': level} for case, level in pairs]


# Each case contains a name, a tuple of function arguments and the expected result.
CHECKS = {
    1: ('select_focus', [
        ('empty results', ([],), None),
        ('all correct', (rows((0, 0), (2, 2)),), None),
        ('first row', (rows((1, 0)),), 0),
        ('largest shortfall', (rows((1, 0), (3, 1), (2, 2)),), 1),
        ('largest excess', (rows((2, 2), (1, 0), (3, 6)),), 2),
        ('first in a tie', (rows((0, 0), (0, 2), (3, 1)),), 1),
    ]),
    2: ('choose_level', [
        ('first question', ('A', []), 1),
        ('same example', ('A', history(('A', 1))), 2),
        ('new example', ('B', history(('A', 2))), 1),
        ('third level', ('B', history(('A', 2), ('B', 2))), 3),
        ('cap at three', ('A', history(('A', 3))), 3),
        ('return after switching', ('A', history(('A', 1), ('B', 2))), 1),
    ]),
    3: ('numbers_ok', [
        ('no numbers', ('Did the counter change?', set()), True),
        ('supported values', ('Why did 70 return 0?', {0, 1, 70}), True),
        ('unsupported value', ('Did 70 or 80 change the count?', {70}), False),
        ('negative number', ('What happens at -1?', {-1}), True),
        ('sign matters', ('What happens at -1?', {1}), False),
        ('repeated evidence', ('What about [70, 70, 100]?', {70, 100}), True),
        ('whole numbers', ('Does 170 count?', {1, 70}), False),
    ]),
}


def check(stage, policy):
    function_name, cases = CHECKS[stage]
    print(f'Stage {stage}: {function_name}')
    try:
        function = getattr(policy, function_name)
    except AttributeError:
        print('Restore the original function name in student.py.')
        return False
    passed = 0
    for label, args, expected in cases:
        sample = deepcopy(args)
        try:
            result = function(*sample)
        except NotImplementedError:
            print(f'Stage {stage} is unfinished. Edit {function_name} in student.py.')
            return False
        except Exception as exc:
            print(f'  {label}: {type(exc).__name__}. Check the input format in milestones.py.')
            continue
        if sample != args:
            print(f'  {label}: the function changed an input. Return a value instead.')
        elif type(result) != type(expected) or result != expected:
            print(f'  {label}: expected {expected!r}, received {result!r}')
        else:
            passed += 1
    print(f'{passed}/{len(cases)} checks passed.')
    return passed == len(cases)
