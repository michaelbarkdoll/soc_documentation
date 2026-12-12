"""Identify old passage records to remove during a handbook update."""


def rule(stored, active):
    """Deduplicate obsolete IDs and sort them so the audit is repeatable."""
    return sorted(set(stored) - set(active))
