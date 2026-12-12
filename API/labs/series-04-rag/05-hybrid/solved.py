"""Fuse two ordered search lists using reciprocal ranks."""


def rule(keyword_rank, dense_rank):
    """The first place in either list has rank 1. Both lists have equal weight."""
    if keyword_rank < 1 or dense_rank < 1:
        raise ValueError("Ranks start at 1.")
    return 1 / (60 + keyword_rank) + 1 / (60 + dense_rank)
