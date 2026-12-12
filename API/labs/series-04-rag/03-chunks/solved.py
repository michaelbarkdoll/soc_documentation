"""Calculate the distance between consecutive passage starts."""


def rule(size, overlap):
    """Require forward progress with no gap between consecutive windows."""
    if not 0 <= overlap < size:
        raise ValueError("Overlap must be at least zero and smaller than the window.")
    return size - overlap
