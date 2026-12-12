"""Acceptance tests. Live mode sends one original example per selected lab."""
import argparse
from contextlib import contextmanager
import html
import http.client
import os
import platform
import re
import sqlite3
import subprocess
import sys
import threading
from urllib.parse import urlencode

from run import CASES, LABS, ROOT, exercise, execute, key, message, server


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def child(folder, args, stdin=None):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONPATH=str(ROOT))
    env.pop("SIU_AI_KEY", None)
    test = subprocess.run([sys.executable, "-B", *args], input=stdin, text=True, encoding="utf-8",
                          cwd=folder, capture_output=True, timeout=180, env=env)
    if test.returncode:
        raise AssertionError(test.stderr[-1450:])
    return test.stdout + test.stderr


@contextmanager
def local_site(lesson, task, live):
    with server(lesson, task, live) as site:
        worker = threading.Thread(target=site.serve_forever, args=(.05,), daemon=True)
        worker.start()
        try:
            yield site.server_port
        finally:
            site.shutdown()
            worker.join()


def request(port, params=None):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=210)
    try:
        if params is None:
            conn.request("GET", "/")
        else:
            conn.request("POST", "/run", urlencode(params),
                         {"Content-Type": "application/x-www-form-urlencoded",
                          "Origin": f"http://127.0.0.1:{port}"})
        reply = conn.getresponse()
        return reply.status, reply.read().decode("utf-8")
    finally:
        conn.close()


def web_tests(lesson, task, live=False):
    number = lesson["id"]
    with local_site(lesson, task, live) as port:
        code, page = request(port)
        require(code == 200 and "Run case" in page and html.escape(lesson["title"]) in page, "form")
        require(("SIU live" if live else "Offline practice") in page, "source label")
        ticket = re.search(r'name="ticket" value="([^"]+)"', page)[1]
        submit = lambda c: request(port, {"ticket": ticket, "case": c})
        require(request(port, {"ticket": "invalid", "case": "normal"})[0] == 403, "form ticket")
        require(submit("unknown")[0] == 400, "unknown case")
        for case in (["normal"] if live else CASES):
            code, page = submit(case)
            result = dict((html.unescape(k), html.unescape(v))
                          for k, v in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", page, re.S))
            require(code == 200, f"HTTP {code} {result.get('Run stopped', '')}")
            require(len(result) >= 2 and ("Error" in result) == (case == "error"),
                    "unexpected exercise outcome " + case)
            require(CASES[case] + " result" in page, "result heading")
            if live:
                require(submit("normal")[0] == 409, "duplicate live request")
                require("Review" not in result.values(), "model output needs review")
                if number == "04":
                    require(result["Decision"] == "Blocked" and result["Missing"] == "CS201"
                            and result["Source"] == "Qwen4 native tool call", "tool dispatch")
                elif number == "06":
                    require(result["Target"] == "Match" and result["Citation"].startswith("["),
                            "reranked citation")
                elif int(number) >= 7:
                    prose = result["Question" if number == "08" else "Draft"]
                    require(bool(prose.strip()) and prose != "Not needed", "empty model answer")
                if number == "12":
                    require(result["B after review"] == "unchanged" and
                            result["Approved plan"] != "none", "session isolation")


def offline(number, ui):
    folder = LABS[number]
    log = child(folder, ["-m", "unittest", "tests"])
    match = re.search(r"Ran (\d+) test", log)
    require(match and int(match[1]) > 0 and "skipped" not in log, "test discovery or skip")
    lesson, task = exercise(number)
    for case in CASES:
        fields = execute(task, case, False)
        require(("Error" in fields) == (case == "error"), f"unexpected {case} result")
    for options in ([], ["--starter"]):
        terminal = child(ROOT, ["run.py", number, *options])
        require("Offline practice" in terminal and len(terminal.splitlines()) > 2, "CLI output")
    if ui:
        web_tests(lesson, task)
    if number in {"10", "12"}:
        for choice, word in [("reject\n", "reject"), ("edit CS210\napprove\n", "approved")]:
            transcript = child(ROOT, [folder.name + "/review.py"], choice)
            require(word in transcript.lower(), "human review")
    print(number, "PASS", match[1], "unit tests, solved and starter CLI, three offline cases"
          + (", three web cases and two invalid requests" if ui else "")
          + (", two human reviews" if number in {"10", "12"} else ""), flush=True)
    return int(match[1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ui", action="store_true", help="Add offline HTTP form tests")
    parser.add_argument("--live", action="store_true", help="Run only the live HTTP comparisons")
    parser.add_argument("--lab", choices=LABS, help="Limit checks to one project")
    args = parser.parse_args()
    print(platform.system(), platform.release(), "Python", platform.python_version(),
          "SQLite", sqlite3.sqlite_version, flush=True)
    if args.live:
        key()
    else:
        os.environ.pop("SIU_AI_KEY", None)
    numbers = [args.lab] if args.lab else sorted(LABS)
    if not args.lab:
        require(numbers == [f"{n:02}" for n in range(1, 13)], "Expected exactly 12 exercises")
    failed = []
    total = 0
    for number in numbers:
        try:
            if args.live:
                lesson, task = exercise(number)
                web_tests(lesson, task, live=True)
                print(number, "PASS live SIU web case, repeat blocked", flush=True)
            else:
                total += offline(number, args.ui)
        except Exception as exc:
            failed.append(number)
            text = message(exc) if args.live and not isinstance(exc, AssertionError) else str(exc)
            print(number, "FAIL", text if not args.live else text[:125], flush=True)
    if failed:
        raise SystemExit("Failed labs " + ", ".join(failed))
    print("Passed", len(numbers), "live comparisons" if args.live else f"labs, {total} unit tests")


if __name__ == "__main__":
    main()
