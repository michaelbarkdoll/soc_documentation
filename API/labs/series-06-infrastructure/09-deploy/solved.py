"""From the series folder run python3 lab.py 09 --solved."""


def decide(d):
    """Return whether the configured and expected port numbers match."""
    return d["configured_port"] == d["expected_port"]
