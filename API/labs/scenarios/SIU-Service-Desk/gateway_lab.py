"""Step 4. Measure two replies, then test your retry rule locally."""

from gateway import run_experiment
from service import should_retry


QUESTION = (
    "The fictional Oak Hall help desk is open from 9 a.m. to 4 p.m. today. "
    "Can I visit at 3 p.m. today? "
)
PROMPTS = [
    QUESTION + "Answer in one word.",
    QUESTION + "Answer in two short sentences. Include the desk hours.",
]

# Invented examples for practice. The live run uses only the gateway's results.
EXAMPLES = [
    {
        "text": "Yes.",
        "seconds": 1.6,
        "input_tokens": 44,
        "output_tokens": 2,
        "status": "ok",
    },
    {
        "text": "Yes, you can visit at 3 p.m. The desk is open from 9 a.m. to 4 p.m.",
        "seconds": 4.4,
        "input_tokens": 51,
        "output_tokens": 28,
        "status": "ok",
    },
]


def compare(results):
    print("Compare each complete reply with our classroom target of 4 seconds.")
    for number, row in enumerate(results, start=1):
        if row["status"] != "ok":
            print("Request", number, "| No complete reply to compare.")
            continue

        seconds = row["seconds"]
        if seconds is None:
            timing = "Time unavailable"
        elif seconds <= 4:
            timing = "Within target"
        else:
            timing = "Over target"

        # A missing token count is different from a count of zero.
        incoming = row["input_tokens"]
        outgoing = row["output_tokens"]
        if incoming is None or outgoing is None:
            total = "unavailable"
        else:
            total = incoming + outgoing
        print("Request", number, "|", timing, "| Input + output tokens:", total)

    print("One pair cannot tell us why the times differ.")


def check_rule():
    print("Local simulation only. These checks send no requests.")
    # The first result is a slow success. The other two lack confirmation.
    cases = [(200, 1, False), ("timeout", 1, True), ("timeout", 3, False)]
    for status, attempt, expected in cases:
        retry = should_retry(status, attempt)
        decision = "retry" if retry else "stop"
        print("Attempt", attempt, "|", status, "|", decision)
        if retry != expected:
            print("Review should_retry in Step 4, save service.py and try the saved run.")


if __name__ == "__main__":
    replies = run_experiment(PROMPTS, EXAMPLES)
    if replies:
        compare(replies)
        check_rule()
