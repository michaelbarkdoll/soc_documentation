"""Recover a source ID from the original list that went to the reranker."""


def rule(index, ids):
    """Reject negative positions, even though Python permits them in lists."""
    if not 0 <= index < len(ids):
        raise ValueError("The reranker position is outside the candidate list.")
    return ids[index]
