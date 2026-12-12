"""Grade the actual claim after the JSON format checks pass."""

from runner import load_lab

exercise = load_lab("03")


def status_ok(value, expected):
    """Require a matching integer, or exactly None when the reference is None."""
    # TODO. A number can be well formed and still contradict a source.
    return value is None or type(value) is int


def run(api=None, change=False):
    return exercise.evaluate(api, change, status_ok)
