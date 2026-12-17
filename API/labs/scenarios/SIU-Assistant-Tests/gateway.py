"""Shared SIU lab helper. The default run works offline using teaching examples."""
import argparse
from getpass import getpass, GetPassWarning
from http.client import HTTPSConnection, HTTPException
import json
import sys
from time import perf_counter
import warnings

HOST = "api.cs.siu.edu"
PATH = "/v1/chat/completions"
MODEL = "Qwen4-35B-A3B-128K"


class LabError(ValueError):
    """Only messages we wrote ourselves are safe to show in the terminal."""


def request_body(prompt):
    """The prompt is the only part of the request body that changes."""
    return {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "reasoning_effort": "low",
        "temperature": 0,
        "max_tokens": 1024,
        "stream": False,
    }


def token_count(usage, name):
    value = usage.get(name) if isinstance(usage, dict) else None
    if type(value) is int and value >= 0:
        return value
    return None  # Missing measurements are different from a count of zero.


def read_reply(data, seconds):
    choice = data["choices"][0]
    text = choice["message"]["content"]
    if choice.get("finish_reason") not in (None, "stop") or not isinstance(text, str) or not text.strip():
        raise ValueError("Incomplete answer.")
    usage = data.get("usage")
    return {
        "status": "ok", "text": text.strip(), "seconds": seconds,
        "input_tokens": token_count(usage, "prompt_tokens"),
        "output_tokens": token_count(usage, "completion_tokens"),
    }


def ask(prompt, key):
    """One HTTPS request. No automatic redirects, proxy, or retries."""
    body = json.dumps(request_body(prompt)).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    connection = HTTPSConnection(HOST, timeout=60)
    try:
        start = perf_counter()
        connection.request("POST", PATH, body, headers)
        response = connection.getresponse()
        if response.status != 200:
            problem = {
                400: "Check that you are running the supplied lab files.",
                401: "Check your SIU key.",
                403: "Check your campus connection and Qwen4 access.",
                404: "Check model availability in the SIU gateway guide.",
                429: "Rate limit reached. Stop and use the saved examples.",
            }.get(response.status, "Check the SIU gateway status page.")
            raise LabError(f"HTTP {response.status}. {problem}")
        raw = response.read(1_000_001)
        seconds = perf_counter() - start
        if len(raw) > 1_000_000:
            raise LabError("The reply was too large.")
    finally:
        connection.close()
    try:
        result = read_reply(json.loads(raw), seconds)
    except (ValueError, TypeError, KeyError, IndexError, AttributeError, RecursionError):
        raise LabError("The reply was incomplete or unreadable.") from None
    if key in result["text"]:
        raise LabError("The reply could not be displayed safely.")
    return result


def private_key():
    if not sys.stdin.isatty():
        raise SystemExit("Open an interactive terminal to enter your key. Nothing sent.")
    with warnings.catch_warnings():
        warnings.simplefilter("error", GetPassWarning)
        try:
            key = getpass("SIU API key (hidden): ").strip()
        except GetPassWarning:
            raise SystemExit("No private terminal prompt available. Nothing sent.") from None
    if not key or not key.isascii() or not key.isprintable() or " " in key:
        raise SystemExit("Check your key. Nothing sent.")
    return key


def plain(text):
    # Keep replies readable without letting them send controls to the terminal.
    line = "".join(c if c.isprintable() else ascii(c)[1:-1] for c in text)
    encoding = sys.stdout.encoding or "ascii"
    return line.encode(encoding, "backslashreplace").decode(encoding)


def show(number, row):
    print(f"\nReply {number} (check the claims):", plain(row["text"]))
    if row["seconds"] is not None:
        print(f'Elapsed: {row["seconds"]:.3f} s', end=" | ")
        for label, field in [("Input tokens", "input_tokens"), ("Output tokens", "output_tokens")]:
            value = row[field]
            print(label + ":", value if value is not None else "unavailable",
                  end=" | " if field == "input_tokens" else "\n")


def run_experiment(prompts, examples):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--live", action="store_true", help="Preview and confirm live SIU requests.")
    live = parser.parse_args().live
    if not 1 <= len(prompts) == len(examples) <= 4:
        raise SystemExit("Check the supplied lab files. Nothing sent.")
    count = len(prompts)
    for n, prompt in enumerate(prompts, 1):
        print(f"\nPrompt {n} of {count}:\n{prompt}")
    if not live:
        print("\nSAVED EXAMPLES | Fictional replies and measurements. No requests sent.")
        results = []
        for n, sample in enumerate(examples, 1):
            if isinstance(sample, str):
                sample = dict(text=sample, status="ok", seconds=None, input_tokens=None, output_tokens=None)
            show(n, sample)
            results.append(sample)
        return results

    print(f"\nLIVE | Up to {count} requests, one at a time, to https://{HOST}{PATH}")
    print("Model:", MODEL, "| Stop on first error. No automatic retries.")
    try:
        if input("Type send to continue, or press Enter to cancel: ").strip() != "send":
            raise SystemExit("Canceled. No requests sent.")
        key = private_key()
    except (KeyboardInterrupt, EOFError):
        raise SystemExit("\nCanceled. No requests sent.") from None

    results = []
    for n, prompt in enumerate(prompts, 1):
        print(f"\nSending {n} of {count}...", flush=True)
        try:
            row = ask(prompt, key)
        except TimeoutError:
            problem = "Timeout. The server may have processed the request."
        except (OSError, HTTPException):
            problem = "Connection failed. Check campus or SIU VPN access."
        except LabError as error:
            problem = str(error)
        except ValueError:
            problem = "Invalid request or response. Check the supplied files."
        except KeyboardInterrupt:
            problem = "Interrupted. The last request may have reached the gateway."
        else:
            show(n, row)
            results.append(row)
            continue
        raise SystemExit(f"{problem}\nStopped at request {n}. Run without --live for saved examples.")
    return results

