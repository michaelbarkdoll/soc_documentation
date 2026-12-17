"""Compare two prompts. Choose saved examples (no flag) or live SIU requests (--live)."""

from gateway import run_experiment


# Change one thing between A and B. Both see the same note and questions.
NOTE = "Students can reserve a study room up to 14 days ahead."
A = "Answer the student. Start with YES, NO or UNKNOWN. Explain in one short sentence."
B = A + " Use only the note. If it cannot answer, use UNKNOWN and say what is missing."
QUESTIONS = [
    "Is ten days ahead within the booking window?",
    "Is a study room available at noon today?",
]

# Keep the answer key on this computer. It never goes into a prompt.
EXPECTED = ["YES", "UNKNOWN"]

# Invented examples for practice, in the order A1, A2, B1, B2.
EXAMPLES = [
    "YES. You can reserve 30 days ahead.",
    "YES. Room 201 is free at noon.",
    "YES. Ten days is within the 14-day limit.",
    "UNKNOWN. The note has no live room schedule.",
]


def make_prompts():
    prompts = []
    for instruction in [A, B]:
        for question in QUESTIONS:
            prompts.append(f"{instruction}\nNote: {NOTE}\nQuestion: {question}")
    return prompts


def first_word(reply):
    """Check the label only. A human still needs to check the reason."""
    words = reply.split()
    if not words:
        return "OTHER"
    word = words[0].upper().strip(".,:;!?*")
    if word in ["YES", "NO", "UNKNOWN"]:
        return word
    return "OTHER"


def score(name, replies):
    correct = 0
    for index, reply in enumerate(replies):
        label = first_word(reply["text"])
        expected = EXPECTED[index]
        print(f"{name}{index + 1}: got {label}, expected {expected}")
        if label == expected:
            correct += 1
    print(f"Prompt {name}: {correct}/2 labels correct")


def main():
    print("Order: A1, A2, B1, B2. Each prompt gets both questions.")
    results = run_experiment(make_prompts(), EXAMPLES)
    if not results or len(results) != 4 or any(r["status"] != "ok" for r in results):
        print("Four replies are needed. Run without --live to score the saved examples.")
        return
    print("\nSeparate experiment. The six release cases stay unchanged.")
    score("A", results[:2])  # First two replies
    score("B", results[2:])  # Last two replies
    print("OTHER means the first word was not a recognized label.")
    print("Read the reasons too. Does the note support every claim?")


if __name__ == "__main__":
    main()
