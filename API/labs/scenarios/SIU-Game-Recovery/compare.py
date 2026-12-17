"""Compare two local LangSmith RunTree exports. No cloud account or uploads."""
from html import escape
import argparse
import json
from pathlib import Path
from record import ROOT

EDITS = {"try_preset", "disable_glow"}


def counts(record):
    steps = record["steps"]
    return {
        "Model decisions": sum(s["kind"] == "llm" for s in steps),
        "Tool runs including tests": sum(s["kind"] == "tool" for s in steps),
        "Edits applied": sum(s["name"] in EDITS for s in steps),
        "Restores": sum(s["name"] in ("Restore", "Emergency restore") for s in steps),
    }


def details(record):
    bits = []
    for s in record["steps"]:
        body = ""
        for label, values in [("Inputs", s["inputs"]), ("Outputs", s["outputs"])]:
            body += "<h3>" + label + "</h3><dl>"
            for field, value in values.items():
                body += "<dt>" + escape(str(field)) + "</dt><dd>" + escape(str(value)) + "</dd>"
            body += "</dl>"
        note = " · ".join(f"{k}={v}" if k in ("recommendation", "verified") else str(v)
                          for k, v in s["outputs"].items())
        bits.append("<li><details><summary>" + escape(s["name"]) + "<span>" +
                    escape(note) + "</span></summary>" + body + "</details></li>")
    return "<ol>" + "".join(bits) + "</ol>"


def compare(a, b, dest, filenames=None):
    if a["trace_id"] == b["trace_id"] or a["scenario"]["rule"] == b["scenario"]["rule"]:
        raise ValueError("Choose two distinct traces, one for each rule.")
    if any(a["scenario"][k] != b["scenario"][k] for k in ("case", "mode")):
        raise ValueError("Use the same game case and the same request mode.")
    if a["scenario"]["rule"] == "file first":
        a, b = b, a
    if filenames is not None:
        print("Run A (preset first):", filenames[a["trace_id"]])
        print("Run B (file first):", filenames[b["trace_id"]])
    first, second = counts(a), counts(b)
    rows = ""
    for k in first:
        print(k, first[k], "->", second[k])
        rows += f'<tr><th scope="row">{k}</th><td>{first[k]}</td><td>{second[k]}</td></tr>'
    panels = ""
    for run in (a, b):
        heading = escape(run["scenario"]["rule"].capitalize())
        panels += ("<section><h2>" + heading + "</h2><p>" + escape(run["result"]) +
                   "</p><small>Trace " + escape(run["trace_id"]) + "</small>" + details(run) + "</section>")
        print(heading, "|", run["result"])
    info = escape(a["scenario"]["case"] + " · " + a["scenario"]["mode"])
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; base-uri 'none'">
<title>Firefly Relay · Two local traces</title><link rel="stylesheet" href="game/trace.css"></head>
<body><main><header>Firefly Relay · LangSmith SDK · Local comparison · {info}</header>
<h1>Which investigation would you repeat?</h1>
<p>Check both test outcomes before judging the length of each run. Open a step to inspect the input and output.</p>
<table><caption>Recorded activity</caption><thead><tr><th scope="col">Measure</th>
<th scope="col">Preset first</th><th scope="col">File first</th></tr></thead><tbody>{rows}</tbody></table>
<div>{panels}</div><p>These are local records. No trace was uploaded.</p></main></body></html>"""
    dest.write_text(page, encoding="utf-8")


def load(path):
    if not path.is_file() or path.stat().st_size > 100000:
        raise ValueError("Check the trace filename.")
    return json.loads(path.read_text(encoding="utf-8"))


def pair(folder):
    choices = {}
    for path in sorted(folder.glob("run-*.json"), reverse=True):
        record = load(path)
        case = record["scenario"]
        if case["case"] == "club" and case["mode"] == "replay" and record["result"].startswith("Ready"):
            choices.setdefault(case["rule"], (path.name, record))
    if len(choices) != 2:
        raise ValueError("Finish a successful club replay with each rule. See steps 5 and 6.")
    return list(choices.values())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("traces", nargs="*")
    args = parser.parse_args()
    try:
        if args.traces and len(args.traces) != 2:
            parser.error("Specify two local trace files or none.")
        if args.traces:
            selected = [(Path(p).name, load(Path(p))) for p in args.traces]
        else:
            selected = pair(ROOT / "runs")
        filenames = {record["trace_id"]: name for name, record in selected}
        records = [record for name, record in selected]
        compare(*records, ROOT / "comparison.html", filenames)
    except (OSError, ValueError, KeyError) as error:
        raise SystemExit("Check the two practice runs. " + str(error)) from None
    print("Open comparison.html in your browser.")
