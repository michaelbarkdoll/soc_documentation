"""From the series folder run python3 lab.py 07 --solved."""


def decide(d):
    """Count completed jobs. Reserve one request for a fallback. Do not exceed jobs."""
    return min(d["jobs"], max(0, d["budget"] - 1))
