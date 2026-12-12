"""From the series folder run python3 lab.py 02 --solved."""


def decide(d):
    """Return a Boolean. Require a positive user ID and a runtime secret."""
    return d["uid"] > 0 and d["mounted"]
