"""Run from the project folder with your own service.py. No network required."""
from simulation import identifiers, probe, schedule
from service import choose_worker, should_retry, publish, within_target, ready


def check():
    def expect(value, detail):
        if not value:
            raise ValueError(detail)

    for times, index in [([0], 0), ([2, 0, 0], 1), ([8, 6, 4], 2), ([2, 2], 0)]:
        expect(choose_worker(times[:]) == index, "Step 3: choose the earliest free worker. Break ties from the left.")
    for code in [200, 400, 429, "timeout", 404]:
        for attempt in [1, 2, 3, 4]:
            expect(should_retry(code, attempt) == (code in [429, "timeout"] and attempt <= 2),
                   "Step 4: check the status and stop after three total attempts.")
    ledger = []
    for key in ["R01", "R01", "R02", "R01"]:
        publish(key, ledger)
    expect(ledger == ["R01", "R02"], "Step 5: retain one post for each distinct ID.")
    expect(probe("timeout", should_retry, publish) == (["timeout", 200], ["R07"]),
           "Step 5: one lost confirmation should leave one reply.")
    ids = identifiers(8)
    fast = schedule(ids, 4, "v1", choose_worker)
    slow = schedule(ids, 4, "v2", choose_worker)
    short = schedule(ids, 3, "v1", choose_worker)
    for rows, wanted in [(fast, True), (fast[::-1], True), (slow, False), (short, False),
                         (fast[:-1], False), (fast[:-1] + [fast[0]], False),
                         (fast + [fast[0]], False), (fast[:-1] + [dict(fast[-1], id="R99")], False)]:
        expect(within_target(rows, ids) == wanted, "Step 6: verify each ID once and every latency at most 4.")
    for good, code, posts, want in [(True, 200, ["R07"], True), (False, 200, ["R07"], False),
                                    (True, 429, [], False), (True, "timeout", ["R07"], False),
                                    (True, 200, ["R07", "R07"], False), (True, 200, ["R01"], False)]:
        expect(ready(good, code, posts) == want, "Step 7: check the queue, final status and the R07 post.")
    print("PASS | routing, retries, unique replies, deadlines and release checks")


if __name__ == "__main__":
    try:
        check()
    except ValueError as error:
        raise SystemExit(str(error)) from None
