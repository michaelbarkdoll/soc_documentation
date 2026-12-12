"""From the series folder run python3 lab.py 06 --solved."""


def decide(d):
    """Count attempts through the first 200, the end of events or the attempt limit."""
    used = 0
    for event in d["events"][:d["max_attempts"]]:
        used += 1
        if event == "200":
            break
    return used
