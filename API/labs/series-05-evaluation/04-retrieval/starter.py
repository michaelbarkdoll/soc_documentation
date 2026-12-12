"""Compute the reciprocal of the first correct position."""

from runner import load_lab

exercise = load_lab("04")


def reciprocal_rank(order, target):
    """Return 0 for a miss, 1 for first, 1/2 for second and so on."""
    # TODO. Give partial credit when a correct passage appears below first.
    return float(target in order[:1])


def run(api=None, change=False):
    return exercise.evaluate(api, change, reciprocal_rank)
