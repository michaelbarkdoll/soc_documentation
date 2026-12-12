"""From the series folder run python3 lab.py 10 --solved."""


def decide(d):
    """Choose the newest healthy release from oldest to newest. Otherwise return "stop"."""
    for name, ok in reversed(list(zip(d["releases"], d["healthy"]))):
        if ok:
            return name
    return "stop"
