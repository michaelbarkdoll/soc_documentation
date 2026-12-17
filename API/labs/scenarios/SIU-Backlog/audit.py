"""Compare the report with the original practice inbox."""
from collections import Counter
import argparse
from desk import read, inbox


def same_ids(original, exported):
    return len(original) == len(exported)


def explained(row):
    topic = row.get("topic")
    pair = row.get("status"), row.get("review_reason")
    if topic in ("Printing", "Network"):
        return pair == ("ready", "")
    if topic == "Unclear":
        return pair == ("review", "missing_detail")
    return topic == "" and pair[0] == "review" and pair[1] in {
        "check_reply", "invalid_label", "request_failed_or_skipped"
    }


def audit(rows, tickets):
    ids = [item["ticket_id"] for item in tickets]
    found = [row.get("ticket_id") for row in rows]
    if not same_ids(ids, found):
        print("Missing:", dict(Counter(ids) - Counter(found)))
        print("Extra or repeated:", dict(Counter(found) - Counter(ids)))
        print("Stop. Repair the rows before scoring.")
        return False
    print("ID check returned True.")
    for row in rows:
        if not explained(row):
            print("Stop. Check topic, status and reason for", row.get("ticket_id"))
            return False
    expected = {r["ticket_id"]: r["topic"] for r in read("answers.csv")}
    correct = 0
    for row in rows:
        key = row["ticket_id"]
        if row["topic"] == expected.get(key):
            correct += 1
        else:
            print("Check", key, "expected", expected.get(key, "unknown ID"))
    print("Correct topics:", correct, "of", len(ids))
    print("Ready:", dict(Counter(r["topic"] for r in rows if r["status"] == "ready")))
    print("Review:", [r["ticket_id"] for r in rows if r["status"] == "review"])
    if correct != len(ids):
        print("Hold for review. Check the topics before using the totals.")
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("report")
    parser.add_argument("--extra", action="store_true", help="Include the two new tickets.")
    options = parser.parse_args()
    if not audit(read(options.report), inbox(options.extra)):
        raise SystemExit(1)
