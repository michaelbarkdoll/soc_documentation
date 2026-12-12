"""From the series folder run python3 lab.py 04 --solved."""


def decide(d):
    """Return whether the substring paris occurs, ignoring letter case."""
    return "paris" in d["text"].casefold()
