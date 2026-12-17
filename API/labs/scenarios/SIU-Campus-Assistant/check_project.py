"""Final local checks. No key, network, or external packages required."""
from copy import deepcopy

import assistant
from practice import DECLINE, QUESTION, RULE, LINK, load_sources, score, words


def require(condition, message):
    if not condition:
        raise SystemExit("Check failed. " + message)


def main():
    sources = load_sources()
    require(hasattr(assistant, "retrieve"), "Add retrieve in step 3.")
    require(score(assistant.answer, sources), "Review the failed examples in step 7.")
    require(assistant.answer(QUESTION, sources) == f"{RULE} [R1]\n{LINK}",
            "Restore the original R1 text and URL.")
    first = assistant.retrieve(QUESTION, sources)
    require(first and first["id"] == "R1", "Skip the inactive note in step 4.")
    require(assistant.retrieve(QUESTION, []) is None, "Handle an empty list.")
    require(assistant.answer(QUESTION, []) == DECLINE, "Decline without a source.")

    # Change only an in-memory test copy. No test writes to sources.json.
    changed = deepcopy(sources)
    room = next(item for item in changed if item["id"] == "R1")
    room["text"] = "Test revision of the room excerpt."
    require(assistant.answer(QUESTION, changed) == f"{room['text']} [R1]\n{LINK}",
            "Read the text from the selected source in step 5.")
    room["active"] = False
    require(assistant.answer(QUESTION, changed) == DECLINE,
            "Do not use an inactive source, even when no other room source is active.")
    for question in ("", "Is a study room available this afternoon?",
                     "Can I take home borrowed headphones?",
                     "Can three of us reserve a study room for eight hours?",
                     "How long can I borrow headphones and keep a laptop?"):
        require(assistant.answer(question, sources) == DECLINE,
                "Compare all the words of the question in order.")
    for source in sources:
        if source["active"]:
            for question in source["questions"]:
                expected = f"{source['text']} [{source['id']}]\n{source['url']}"
                alternate = "   ".join(words(question)).upper()
                require(assistant.answer(alternate, sources) == expected,
                        "Check case and spacing in step 7.")
    print("PASS | Active sources, citations, revisions and declines.")


if __name__ == "__main__":
    main()
