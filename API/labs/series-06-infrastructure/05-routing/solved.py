"""From the series folder run python3 lab.py 05 --solved."""


def decide(d):
    """Map embed and chat to their API paths. Return "unsupported" otherwise."""
    routes = {"embed": "/v1/embeddings", "chat": "/v1/chat/completions"}
    return routes.get(d["task"], "unsupported")
