"""Lab 08. Run from the series folder with python 08-capstone/solved.py."""


def f1(tp, fp, fn):
    """Return the class F1 from counts of true positives, false positives and false negatives. Use zero when the denominator is zero. Reject negative counts with ValueError."""
    if min(tp, fp, fn) < 0:
        raise ValueError("Counts must be nonnegative.")
    denominator = 2 * tp + fp + fn
    return 2 * tp / denominator if denominator else 0.0


if __name__ == "__main__":
    print(f1(2, 0, 1))
