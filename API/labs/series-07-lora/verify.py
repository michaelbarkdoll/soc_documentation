"""Series 7 checks. Default uses only Python's standard library and offline fixtures.

python verify.py
python verify.py --platform
python verify.py --platform --live
python verify.py --platform --live --only 03
"""
import argparse
from html import escape
from http.client import HTTPConnection
import math
import os
import platform
import subprocess
import sys
import threading
from unittest.mock import patch

from experiment import dataset, display, run, winner
from run import labels, render, server
from siu import CHAT, DECIDE, Gateway, LABELS
from tasks import (ROOT, audit, check_seal, folder, heldout, metrics, partition,
                   read, review, split)


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def rejects(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise AssertionError("An invalid example was accepted.")


def web(record):
    """Fetch the same HTML a learner opens. Never print returned HTML or prompts."""
    page = render(record)
    title = escape(read(record["lab"], "lesson.json")["title"])
    for mark in ("<h1>" + title, labels(record), '<th scope="row">', '<th scope="col">',
                 "<caption>Changed example" if record["change"] else "<caption>First run"):
        need(mark in page, "Missing report content or table semantics.")
    with server(page) as srv:
        worker = threading.Thread(target=srv.serve_forever, args=(0.01,), daemon=True)
        worker.start()
        try:
            for url, headers, status in [("/", {}, 200), ("/missing", {}, 404),
                                         ("/", {"Host": "invalid.example"}, 403)]:
                client = HTTPConnection("127.0.0.1", srv.server_port, timeout=10)
                try:
                    client.request("GET", url, headers=headers)
                    response = client.getresponse()
                    data = response.read()
                    need(response.status == status, "Unexpected local HTTP status.")
                    if status == 200:
                        need(data.decode("utf-8") == page, "Response changed in transit.")
                        need(response.getheader("Cache-Control") == "no-store",
                             "A local report could be cached.")
                finally:
                    client.close()
        finally:
            srv.shutdown()
            worker.join(timeout=3)
            need(not worker.is_alive(), "Report worker did not stop.")


def negative(n):
    """One lab-specific failure in addition to the HTTP error paths."""
    train, val = split()
    if n == 1:
        fake = object.__new__(Gateway)
        with patch.object(fake, "qwen", return_value={"unexpected": "network"}):
            rejects(fake.classify, read(1))
    elif n == 2:
        groups = read(2, "groups.json")
        groups["validation"].append(groups["train"][0])
        rejects(partition, train + val, groups)
    elif n == 3:
        attempt = dict(read(3)[0], text=val[0]["text"], review="accept")
        kept, why = review([attempt], train, val, heldout())
        need(not kept and why == ["protected overlap"], "Validation copy was accepted.")
    elif n == 4:
        rejects(metrics, val, ["unknown"] * len(val))
    elif n == 5:
        rows, valid = dataset()
        rejects(audit, rows + [valid[0]], valid, [])
    elif n == 6:
        a, b = dict(score=0.7, rank=4), dict(score=0.7, rank=2)
        need(winner([a, b]) == winner([b, a]) == b, "Selection depends on trial order.")
    elif n == 7:
        with patch("experiment.read", return_value=[]):
            rejects(dataset)
    elif n == 8:
        rejects(check_seal, [])


def trial_ok(trial, val):
    stats, rank = trial["stats"], trial["rank"]
    need(stats["changed"] is True and stats["rank"] == rank, "Missing LoRA change.")
    need(stats["lora"] == 1024 * rank and stats["head"] == 387, "Wrong trainable counts.")
    need(stats["total"] - stats["base"] == stats["trainable"] == stats["lora"] + 387,
         "Wrong denominator for trainable fraction.")
    need(stats["steps"] == 30 and len(stats["losses"]) == 6 and
         all(math.isfinite(v) and v >= 0 for v in stats["losses"]), "Invalid loss trace.")
    score = metrics(val, trial["predictions"])["macro_f1"]
    need(math.isclose(score, trial["score"]), "Wrong validation score.")
    metrics(val, trial["base"])


def inspect_record(record):
    """Check integrity without demanding that one classifier beats another."""
    n, local, remote = record["lab"], record["local"], record["siu"]
    train, val = split()
    if n == 1:
        for name in ("Qwen4", "retrieval", "D3-Nano"):
            metrics(read(1), remote[name])
    elif n == 2:
        ids = {r["id"] for r in train}
        need(len(remote) == 3 and set(remote) <= ids and set(remote.values()) <= ids,
             "Unexpected training ticket pairs.")
    elif n == 3:
        need(len(remote) == 6 and all(p["label"] in LABELS and p["text"] for p in remote),
             "Incomplete proposal batch.")
    elif n == 4:
        need(set(local["tokens"]) == {r["id"] for r in val}, "Missing tokens.")
        for tokens in local["tokens"].values():
            need(tokens[0] == "[CLS]" and tokens[-1] == "[SEP]" and len(tokens) <= 64,
                 "Invalid token boundaries.")
        metrics(val, local["base"])
        metrics(val, remote["Qwen4"])
    elif n == 5:
        need(local["rank"] == (2 if record["change"] else 4), "Wrong training variant.")
        trial_ok(local, val)
        metrics(val, remote["Qwen4"])
    elif n in (6, 8):
        selection = local if n == 6 else local["selection"]
        trials = selection["trials"]
        wanted = [2, 4, 8] if n == 6 and record["change"] else [2, 4]
        need([t["rank"] for t in trials] == wanted, "Unexpected rank search.")
        for t in trials:
            trial_ok(t, val)
        need(winner(trials)["rank"] == selection["rank"] == local["rank"],
             "Rank differs from the validation selection.")
        if n == 6:
            need(remote["pattern"] and remote["probe"], "Missing error analysis.")
        else:
            # Check the selection before looking at any test predictions.
            test = heldout()
            for outputs in (local["base"], local["adapter"], remote["Qwen4"], remote["D3-Nano"]):
                metrics(test, outputs)
    elif n == 7:
        need(local["reload_equal"] and local["rollback_equal"]
             and local["predictions"] == local["reenabled"], "Round trip failed.")
        for outputs in (local["predictions"], local["base"], remote["Qwen4"]):
            metrics(val, outputs)
    _, heads, rows, details = display(record)
    need(rows and details and all(len(row) == len(heads) for row in rows), "Report is incomplete.")
    web(record)


def check(n):
    """Offline entry point used by run.py --test, with no credentials passed to child tests."""
    env = {k: v for k, v in os.environ.items() if k.upper() != "SIU_AI_KEY"}
    subprocess.run([sys.executable, "-X", "utf8", "-B", str(folder(n) / "tests.py")],
                   check=True, timeout=90, cwd=ROOT, env=env)
    negative(n)
    for change in (False, True):
        result = run(n, fixture=True, change=change, save=False)
        need(not result["live"] and not result["cpu"], "Fixture has incorrect source labels.")
        inspect_record(result)
    print(f"{n:02d} offline PASS. Solved example, negative case, two fixture views, HTTP 200/404/403.",
          flush=True)


def show(record):
    """Keep logs to measured scores, counts and known class labels."""
    n, local, remote = record["lab"], record["local"], record["siu"]
    prefix = f"{n:02d} {labels(record)} " + ("change" if record["change"] else "first")
    if n == 1:
        info = {k: remote[k] for k in ("Qwen4", "retrieval", "D3-Nano")}
    elif n == 2:
        groups = {r["id"]: r["group"] for r in split()[0]}
        info = {"same_group": sum(groups[a] == groups[b] for a, b in remote.items()), "pairs": 3}
    elif n == 3:
        info = {"proposed": len(remote), "frozen_training_rows": len(dataset()[0])}
    elif n == 6:
        info = {"selected": local["rank"], "analysis_received": True, "validation_f1":
                {t["rank"]: round(t["score"], 4) for t in local["trials"]}}
    else:
        info = {"scores": display(record)[2]}
        if n == 5:
            s = local["stats"]
            info.update(rank=local["rank"], steps=s["steps"], changed=s["changed"],
                        trainable=s["trainable"], losses=s["losses"])
        if n == 7:
            info.update(reload=local["reload_equal"], rollback=local["rollback_equal"])
        if n == 8:
            info.update(rank=local["rank"], per_class_f1=display(dict(record, change=True))[2])
    print(prefix, info, flush=True)


def platform_lab(n, api):
    start = len(api.calls) if api else 0
    first = run(n, api=api, save=False)
    need(first["live"] == bool(api) and first["cpu"] == (n >= 4), "Unexpected run mode.")
    if api:
        calls = api.calls[start:]
        qwen, d3 = (2 if n == 1 else 1), {1: 3, 8: 9}.get(n, 0)
        need(calls.count("chat/completions") == qwen and calls.count("decisions") == d3,
             "A live task did not complete all expected calls.")
    inspect_record(first)
    show(first)
    # Only Labs 05 and 06 change the fitted model. Keep the same live answers
    # and frozen predictions for alternate views. Never tune on the test set.
    changed = dict(first, change=True)
    if n in (5, 6):
        changed = run(n, change=True, save=False)
        need(changed["cpu"] and not changed["live"], "Missing CPU comparison.")
    inspect_record(changed)
    show(changed)
    print(f"{n:02d} platform PASS. HTTP 200/404/403 for both views.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", action="store_true", help="Run actual CPU checks after setup.")
    parser.add_argument("--live", action="store_true", help="Also use SIU inference once per selected lab.")
    parser.add_argument("--only", nargs="+", type=int, choices=range(1, 9), metavar="NN")
    args = parser.parse_args()
    labs = list(dict.fromkeys(args.only or range(1, 9)))
    print(platform.system(), platform.machine(), "Python", platform.python_version(), flush=True)
    for n in labs:
        check(n)
    if not (args.platform or args.live):
        print("Offline checks only. No real training or SIU inference requested.")
        return
    if any(n >= 4 for n in labs):
        from test_engine import check_engine
        need(check_engine() == 3, "Missing engine checks.")
    api = Gateway() if args.live else None
    if api:
        need(api.check() == [CHAT, DECIDE], "Required SIU models missing.")
        print("GET /v1/models PASS", CHAT, DECIDE, flush=True)
    failed = []
    for n in labs:
        try:
            platform_lab(n, api)
        except Exception as exc:
            # Never include arbitrary model text, prompts or credentials in reports.
            print(f"{n:02d} FAILED ({type(exc).__name__}). Review setup and rerun with --only {n:02d}.",
                  flush=True)
            failed.append(n)
    if api:
        print("Successful requests", {r: api.calls.count(r) for r in
                                      ("models", "chat/completions", "decisions")}, flush=True)
    else:
        print("Live SIU checks were not requested.")
    if failed:
        raise SystemExit("Failed lab numbers: " + ", ".join(map(str, failed)))
    print(f"All {len(labs)} requested platform checks passed.", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        raise SystemExit(f"Verification failed ({type(exc).__name__}). Check the lab files, "
                         "SETUP.md and gateway access for live runs.") from None
