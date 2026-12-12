"""From the series folder run python3 lab.py 01 --solved."""


def decide(d):
    """Return the elapsed milliseconds. The two timestamps share one clock."""
    return d["end_ms"] - d["start_ms"]
