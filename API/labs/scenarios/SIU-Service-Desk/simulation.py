"""A deterministic paper clock. No servers, real waits or model calls."""
import argparse

# Each entry is what the caller hears on the next attempt.
# For this exercise only, a timeout occurs AFTER a reply was posted.
CASES = {
    "busy": [429, 200],
    "overload": [429, 429, 429, 200],
    "invalid": [400, 200],
    "timeout": ["timeout", 200],
}
COST = {"v1": 2, "v2": 3}


def identifiers(count):
    return [f"R{i:02}" for i in range(1, count + 1)]


def schedule(requests, workers, version, choose_worker):
    """All requests arrive together at second zero. Ties go to the first worker."""
    free = [0] * workers
    rows = []
    for request_id in requests:
        index = choose_worker(free)
        start = free[index]
        end = start + COST[version]
        free[index] = end
        rows.append({"id": request_id, "worker": index + 1, "wait": start,
                     "work": COST[version], "latency": end})
    return rows


def probe(case, should_retry, publish):
    """Track one separate practice request, including any repeated attempts."""
    posted = []
    trace = []
    for attempt, status in enumerate(CASES[case], start=1):
        if status in (200, "timeout"):
            publish("R07", posted)
        trace.append(status)
        if not should_retry(status, attempt):
            break
    return trace, posted


def run(choose_worker, should_retry, publish, within_target, ready):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("test", nargs="?", default="trace",
                        choices=["trace", "queue", "retry", "release", "shift"])
    parser.add_argument("--workers", type=int, choices=range(1, 5))
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--version", choices=COST, default="v1")
    args = parser.parse_args()
    print("Simulation only. Times are in seconds.")
    if args.test == "retry":
        cases = [args.case] if args.case else list(CASES)
        for case in cases:
            trace, posted = probe(case, should_retry, publish)
            print(case, "| R07 |", trace, "| posts:", len(posted))
        return

    count = 8 if args.test == "shift" else 6
    workers = args.workers or (1 if args.test == "trace" else 2 if args.test == "queue" else 3)
    ids = identifiers(count)
    rows = schedule(ids, workers, args.version, choose_worker)
    print(args.version, "| workers:", workers, "| requests:", count)
    for row in rows:
        print(row["id"], "| W" + str(row["worker"]), "| wait", row["wait"],
              "+ work", row["work"], "= latency", row["latency"])
    met = sum(row["latency"] <= 4 for row in rows)
    print("Within 4 seconds:", met, "of", count)
    if args.test in ("release", "shift"):
        on_time = within_target(rows, ids)
        print("Queue check:", "PASS" if on_time else "FAIL")
    if args.test == "shift":
        # The delivery test starts with a fresh list, separate from the timed batch.
        trace, posted = probe(args.case or "timeout", should_retry, publish)
        print("Separate R07 test:", trace, "| posts:", len(posted))
        print("Decision:", "READY" if ready(on_time, trace[-1], posted) else "HOLD")
