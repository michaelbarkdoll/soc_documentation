"""The logging function accepts only seven public fields."""
from runner import load_lab


def project(row):
    """Build a fresh dictionary with case_id, version, dataset, source, selected,
    correct and version_hash. Set correct to integer 1 or 0 via an exact ID check.
    Keep the question, review note, reference and response history out.
    """
    # TODO: Construct the seven fields explicitly. Do not copy the raw row.
    # Draft projection. The logger stays off while this is incomplete.
    return {"case_id": row["case_id"], "version": row["version"]}


def run(api=None, change=False):
    return load_lab("08").run(api, change, score=project)
