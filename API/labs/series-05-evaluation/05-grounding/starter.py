"""Practice strict first-sentence support before considering relevance."""

from runner import load_lab

exercise = load_lab("05")


def supported(quotation, paragraph):
    """Require a verbatim first sentence, including the final punctuation."""
    # TODO. One shared word is too weak. Find the first '. ' boundary.
    return bool(set(quotation.split()) & set(paragraph.split()))


def run(api=None, change=False):
    return exercise.evaluate(api, change, supported)
