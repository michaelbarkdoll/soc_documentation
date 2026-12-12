"""Attach a revision to a source without changing its stable ID."""


def rule(source_id, version):
    """Keep the ID and version separate until we display the citation."""
    return f"{source_id}@{version}"
