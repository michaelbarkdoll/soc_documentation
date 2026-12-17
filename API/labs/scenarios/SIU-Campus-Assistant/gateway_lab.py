"""Step 5. Compare two answers to one question about a study room."""
from assistant import answer
from gateway import run_experiment
from practice import LINK, QUESTION, RULE, load_sources


# Change only the evidence. Both requests use exactly the same instructions.
WITHOUT_SOURCE = (
    "Answer a student's question about Morris Library in two sentences. "
    "Use only evidence in this request. Cite the source ID in brackets for "
    "each policy claim. Say what you cannot verify.\n"
    f"Question: {QUESTION}"
)

# These are teaching examples. Your live replies may use different words.
EXAMPLES = [
    "I have no room policy to check. I can't confirm whether three people can book three hours.",
    "Three people meet the two-person minimum [R1]. Choose a room with a "
    "four-hour daily limit [R1] and check that you have three hours left "
    "and an open slot.",
]


def main():
    # Check the result of your search. Only the fixed prompts above can be sent.
    local_answer = answer(QUESTION, load_sources())
    if local_answer != f"{RULE} [R1]\n{LINK}":
        raise SystemExit(
            "Finish the R1 citation in step 5 first. Nothing sent. "
            "Compare assistant.py with examples/cited.py.txt and check sources.json."
        )

    # Take the passage from your checked answer, leaving its link in the terminal.
    passage = local_answer.split(" [R1]")[0]
    with_source = WITHOUT_SOURCE + f"\n[R1] {passage}"
    print("1. Without a source    2. With the R1 passage")
    results = run_experiment([WITHOUT_SOURCE, with_source], EXAMPLES)
    if not results or len(results) != 2 or any(r["status"] != "ok" for r in results):
        print("Compare the two saved examples in gateway_lab.py to finish the exercise.")
        return

    print("\nCheck both drafts against your local result:")
    print(local_answer)
    print("1. Without R1, did the draft admit what it could not verify?")
    print("2. With R1, did it cite the minimum group size and the right room limit?")
    print("Both: Did either draft promise a free room without a calendar?")


if __name__ == "__main__":
    main()
