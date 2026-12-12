"""Turn a point estimate into an interval. Keep the sealed selectors unchanged."""
from runner import load_lab


def interval(hits, total):
    """Return lower and upper bounds from the Wilson formula, or None at zero."""
    if total == 0:
        return None
    # TODO: Replace this overconfident interval with the 95% Wilson bounds.
    p = hits / total
    return p, p


def run(api=None, change=False):
    return load_lab("10").run(api, change, score=interval)
