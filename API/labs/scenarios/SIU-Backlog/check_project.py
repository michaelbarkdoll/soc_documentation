"""Check the final functions using the supplied files. No questions are sent."""
import json
from desk import HOME, inbox, read


def main():
    import classify
    from audit import same_ids
    if not hasattr(classify, "make_row"):
        raise SystemExit("Complete step 3 in classify.py before checking the project.")
    answers = json.loads((HOME / "replies.json").read_text(encoding="utf-8"))
    tickets = inbox(extra=True)
    rows = []
    for ticket in tickets:
        message = classify.question(ticket)
        if message not in answers or "Ignore resolved issues." not in message:
            raise SystemExit("Check the message and revised rule in steps 2 and 4.")
        rows.append(classify.make_row(ticket, answers[message]))
    expected = read("samples/verified.csv") + [
        dict(ticket_id=k, topic="Printing", status="ready", review_reason="")
        for k in ("T105", "T106")
    ]
    if rows != expected:
        raise SystemExit("Compare your make_row logic with steps 3 and 6.")
    for value, reason in [("Hardware", "invalid_label"), (None, "request_failed_or_skipped")]:
        row = classify.make_row(tickets[0], value)
        if row != dict(ticket_id="T101", topic="", status="review", review_reason=reason):
            raise SystemExit("Check the two review reasons in step 6.")
    ids = [row["ticket_id"] for row in tickets]
    files = sorted((HOME / "reports").glob("shift-*.csv"))
    if not files:
        raise SystemExit("Complete the six-ticket run in step 7 first.")
    actual_ids = [row["ticket_id"] for row in read(files[-1])]
    if sorted(actual_ids) != sorted(ids):
        raise SystemExit("The latest report needs all six original IDs once. Check step 7.")
    for sample, verdict in [(ids[::-1], True), (ids[1:], False), (ids[:-1] + [ids[0]], False),
                            (ids + [ids[0]], False), (ids + ["T999"], False)]:
        if same_ids(ids, sample) is not verdict:
            raise SystemExit("Check same_ids in audit.py. Count each ID in step 5, even when no ID is missing.")
    print("PASS · 6 tickets, review reasons and ID accounting")


if __name__ == "__main__":
    main()
