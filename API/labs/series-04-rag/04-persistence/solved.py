"""Check whether a saved vector index matches the requested configuration."""


def rule(stored, current):
    """Compare the entire tuple, including the revision."""
    return stored == current
