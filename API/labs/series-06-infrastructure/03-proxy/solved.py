"""From the series folder run python3 lab.py 03 --solved."""


def decide(d):
    """Look up the exact alias. Return "unmapped" if it is missing."""
    return d["routes"].get(d["alias"], "unmapped")
