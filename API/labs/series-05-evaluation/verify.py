"""Run offline acceptance checks. No network models, credentials or instructor files."""
import json
import os
from pathlib import Path
import subprocess
import sys

from runner import ROOT, LABS, evaluate
from gateway import GatewayError


class Outage:
    calls = []

    def fail(self, *args, **kwargs):
        raise GatewayError("Synthetic outage")

    chat = embed = rerank = decide = fail


def command(*args, expected=0):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1",
               MLFLOW_DISABLE_TELEMETRY="true")
    env.pop("SIU_AI_KEY", None)
    proc = subprocess.run([sys.executable, "-X", "utf8", *args], cwd=ROOT, env=env,
                          input="", capture_output=True,
                          encoding="utf-8", timeout=180)
    if proc.returncode != expected:
        raise RuntimeError(f"Unexpected exit {proc.returncode} for {args}: {proc.stderr[-500:]}")
    return proc.stdout.strip()


def check(n):
    observed = []
    for variant in ("original", "change"):
        label = f"{n}-{variant}-solved.html"
        cli = ["runner.py", n, "--report"]
        if variant == "change":
            cli.append("--change")
        record = json.loads(command(*cli))
        assert record["scenario"] == variant and record["mode"] == "offline"
        assert record["calls"] == [] and record["metrics"]
        screen = (ROOT / "reports" / label).read_text(encoding="utf-8")
        assert "OFFLINE EXERCISE" in screen and f"LAB {n}" in screen
        assert '<th scope="row">' in screen and "<script" not in screen
        observed.append(record["metrics"])
    assert observed[0] != observed[1], n
    start = json.loads(command("runner.py", n, "--starter"))
    assert start["source"] == "starter" and start["calls"] == []
    if command("runner.py", n, "--check", expected=1).find("Review ") < 0:
        raise AssertionError("The unedited starter must show a discrepancy.")
    command("runner.py", n, "--live", expected=3)  # no stdin, no key
    try:
        record = evaluate(n, api=Outage())
    except GatewayError:
        pass
    else:
        if not any(("error" in k.lower() or "failure" in k.lower()) and v
                   for k, v in record["metrics"].items()):
            raise AssertionError(f"Lab {n} hid a simulated error")
    print(f"{n} passed: original, change, reports, starter, missing key, API outage", flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Do not use python -O for acceptance tests.")
    os.environ.pop("SIU_AI_KEY", None)
    assert len(LABS) == 10
    command("runner.py", "99", expected=2)
    for n in LABS:
        check(n)
    assert command("runner.py", "--gate").startswith("PASS")
    assert command("runner.py", "--gate", "--inject", expected=1).startswith("HOLD")
    print("Passed 10 labs. The known regression exits 1 as required.")
    print(command("-m", "pytest", "-q"))


if __name__ == "__main__":
    main()
