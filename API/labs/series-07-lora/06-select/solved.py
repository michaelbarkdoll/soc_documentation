"""Lab 06. Run from the series folder with python 06-select/solved.py."""


def choose(scores):
    """Given a dict mapping integer ranks to validation macro F1, return the rank with the highest score. Prefer smaller ranks on ties. Raise ValueError for empty input."""
    if not scores:
        raise ValueError("No validation scores.")
    return max(scores, key=lambda r: (scores[r], -r))


if __name__ == "__main__":
    print(choose({4: 1.0, 2: 1.0}))
