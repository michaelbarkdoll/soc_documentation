"""Lab 01. Run from the series folder with python 01-baselines/solved.py."""


def overlap(left, right):
    """Return the fraction of distinct words shared by two lowercase, space-separated strings. Return 0 for an empty union."""
    a, b = set(left.split()), set(right.split())
    return len(a & b) / len(a | b) if a | b else 0.0


if __name__ == "__main__":
    print(overlap('reset email password', 'reset class password'))
