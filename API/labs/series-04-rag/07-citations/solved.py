"""Check whether a proposed quotation occurs in the selected passage."""


def rule(quote, passage):
    """Discard surrounding whitespace but preserve the actual wording."""
    phrase = quote.strip()
    return bool(phrase) and phrase in passage
