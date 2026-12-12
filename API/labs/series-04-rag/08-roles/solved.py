"""Translate an established role into allowed handbook audiences."""


def rule(role):
    """Give unrecognized roles no access."""
    if role == "staff":
        return ["public", "staff"]
    if role == "student":
        return ["public"]
    return []
