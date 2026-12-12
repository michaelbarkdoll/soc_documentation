"""Find related questions that crossed the split, even when wording differs."""

from runner import load_lab

exercise = load_lab("02")


def shared_families(dev, held):
    """Return a set of family names occurring in both lists of dictionaries."""
    # TODO. This shortcut misses paraphrases. Compare each row's family instead.
    return {d["family"] for d in dev for h in held if d["question"] == h["question"]}


def run(api=None, change=False):
    return exercise.evaluate(api, change, shared_families)
