"""Measure how much of an answer's reference set appears in the first k hits."""


def rule(relevant, retrieved, k):
    """Use distinct IDs and keep unanswerable cases out of the recall mean."""
    targets = set(relevant)
    if not targets:
        return None
    return len(targets.intersection(retrieved[:k])) / len(targets)
