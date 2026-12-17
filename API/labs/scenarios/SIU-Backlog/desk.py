"""File and request helpers. No key is needed to preview or replay."""
import argparse
import csv
import json
from pathlib import Path
from siu import MODEL, connect, ask, failure

HOME = Path(__file__).resolve().parent
COLUMNS = ["ticket_id", "topic", "status", "review_reason"]


def read(name):
    with (HOME / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def inbox(extra=False):
    rows = read("tickets.csv")
    if extra:
        rows += read("extra.csv")
    ids = [row["ticket_id"] for row in rows]
    if not rows or len(rows) > 6 or len(set(ids)) != len(ids):
        raise SystemExit("Use one to six distinct tickets from the practice files.")
    if any(key not in {"T101", "T102", "T103", "T104", "T105", "T106"} for key in ids):
        raise SystemExit("Unrecognized practice ID. Check tickets.csv.")
    return rows


def mode():
    cli = argparse.ArgumentParser(description="Preview before any SIU request.")
    options = cli.add_mutually_exclusive_group()
    options.add_argument("--replay", action="store_true", help="Use saved replies only.")
    options.add_argument("--invalid", action="store_true", help="Replay with a bad T101 label.")
    args = cli.parse_args()
    return "invalid" if args.invalid else "replay" if args.replay else "live"


def collect(prompts):
    run = mode()
    print("Mode:", run)
    for prompt in prompts:
        print("\n--- Message preview ---")
        print(prompt)
    if any(any(part in prompt for part in ("@", "Callback:", "555-0147")) for prompt in prompts):
        raise SystemExit("Practice contact detail detected. No request made.")
    if run != "live":
        saved = json.loads((HOME / "replies.json").read_text(encoding="utf-8"))
        answers = []
        for prompt in prompts:
            if prompt not in saved:
                raise SystemExit("No matching replay. Check the message and rule. No request made.")
            answer = saved[prompt]
            if run == "invalid" and "job says Paused" in prompt:
                answer = "Hardware"
            answers.append(answer)
        print("Offline replay. Zero model requests.")
        return answers

    print("\nDestination:", MODEL, "through the SIU gateway")
    print("Up to", len(prompts), "requests. Use only the supplied fictional data.")
    if input("Type send to continue, or press Enter to cancel: ").strip() != "send":
        raise SystemExit("Canceled. Zero requests. No report written.")
    answers = []
    with connect() as client:
        for prompt in prompts:
            try:
                answers.append(ask(client, prompt))
            except Exception as error:
                print(failure(error))
                # Preserve all rows. Do not keep calling a service after a failure.
                answers += [None] * (len(prompts) - len(answers))
                break
    return answers


def save(rows):
    folder = HOME / "reports"
    folder.mkdir(exist_ok=True)
    for n in range(1, 1000):
        path = folder / f"shift-{n:03}.csv"
        try:
            with path.open("x", encoding="utf-8", newline="") as output:
                writer = csv.DictWriter(output, fieldnames=COLUMNS)
                writer.writeheader()
                writer.writerows(rows)
        except FileExistsError:
            continue
        print("Saved:", path.relative_to(HOME).as_posix())
        return path
    raise SystemExit("Archive your earlier reports first.")
