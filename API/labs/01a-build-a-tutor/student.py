"""Edit these three functions. Restart tutor.py after changing this file.

The website's exercise editor accepts a restricted loop. This module is
regular Python on your own computer. Only edit it with code you understand.
"""
import re


def select_focus(rows):
    """Stage 1. Return the first index with the largest nonzero counting error.

    rows is a list of dictionaries. Compare the integer fields 'expected'
    and 'actual'. A negative error matters as much as a positive one.
    Return None for empty input or if every result matches. Do not mutate rows.
    """
    # TODO: Decide which failure deserves the next question.
    raise NotImplementedError('Complete stage 1 in student.py.')


def choose_level(case, history):
    """Stage 2. Return an integer hint level between 1 and 3.

    case is a string. history lists past turns from oldest to newest.
    Each turn has a 'case' string and a 'level' integer. Start at level 1.
    Advance one level only if the last turn covered the same case. Cap at 3.
    Do not modify history. The caller records the next turn.
    """
    # TODO: Adapt the hint to the conversation.
    raise NotImplementedError('Complete stage 2 in student.py.')


def numbers_ok(question, allowed):
    """Stage 3. Return True if every printed integer belongs to allowed.

    The pattern r'-?[0-9]+' identifies one integer. allowed is a set of ints.
    A question without numbers passes. Check repeated and negative values too.
    The application enforces question length and shape separately.
    """
    # TODO: Screen the evidence cited in a proposed hint.
    raise NotImplementedError('Complete stage 3 in student.py.')
