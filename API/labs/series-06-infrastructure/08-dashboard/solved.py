"""From the series folder run python3 lab.py 08 --solved."""


def decide(d):
    """Return nearest-rank p95 in milliseconds for a nonempty list. Sort a copy."""
    from math import ceil
    times = sorted(d["latencies"])
    return times[ceil(0.95 * len(times)) - 1]
