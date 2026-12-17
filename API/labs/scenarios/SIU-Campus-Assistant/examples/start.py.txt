"""Build a local assistant for a small set of Morris Library questions."""
from practice import DECLINE, run, words


def answer(question, sources):
    lines = []
    for source in sources:
        status = "active" if source["active"] else "inactive"
        lines.append(source["id"] + " | " + status + " | " + source["text"])
    return "\n".join(lines)


if __name__ == "__main__":
    run(answer)
