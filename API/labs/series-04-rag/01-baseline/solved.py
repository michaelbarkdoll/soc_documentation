"""Check the wording of an unaided answer against a reference phrase."""


def rule(answer, expected):
    """Ignore case and whitespace, while rejecting a blank reference."""
    reference = " ".join(expected.casefold().split())
    response = " ".join(answer.casefold().split())
    return bool(reference) and reference in response
