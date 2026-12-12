"""Implement pairing without reading the expected answers."""
from runner import load_lab


def paired(rows):
    """Keep every row in each complete block in low, high, xhigh order.

    Reject unsupported or duplicate levels. Exclude a whole block if one
    effort is absent or any row has an error. Keep wrong model responses.
    """
    # TODO: Group by block, index by effort, then select eligible blocks.
    # The first draft removes only failed calls, leaving unmatched partners.
    return [row for row in rows if not row.get("error")]


def run(api=None, change=False):
    return load_lab("07").run(api, change, score=paired)
