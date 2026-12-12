"""Run exactly one lab. The default path never contacts a model."""
import argparse
import html
import importlib.util
import json
import os
from pathlib import Path
import sys

from gateway import Gateway, GatewayError, read_key

ROOT = Path(__file__).resolve().parent
LABS = {d.name[:2]: d for d in sorted(ROOT.glob("[0-9][0-9]-*")) if d.is_dir()}
os.environ["MLFLOW_ENABLE_ASYNC_LOGGING"] = "false"
os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"
os.environ["MLFLOW_ENABLE_ARTIFACTS_PROGRESS_BAR"] = "false"


def load_lab(number, source="solved"):
    """Give each exercise its own module name, including in a single pytest run."""
    if source not in {"starter", "solved"} or number not in LABS:
        raise ValueError("Choose a two-digit lab and starter or solved.")
    spec = importlib.util.spec_from_file_location(
        f"s05_{number}_{source}", LABS[number] / (source + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def evaluate(number, *, change=False, starter=False, api=None):
    source = "starter" if starter else "solved"
    data = load_lab(number, source).run(api=api, change=change)
    if not isinstance(data, dict) or not data:
        raise ValueError("Expected a nonempty metric dictionary.")
    return {"lab": number, "mode": "live" if api is not None else "offline",
            "scenario": "change" if change else "original", "source": source,
            "metrics": data, "calls": [] if api is None else api.calls}


def render(record):
    """A static, portable result page. No external requests, scripts or secrets."""
    esc = lambda x: html.escape(str(x))
    n = record["lab"]
    meta = json.loads((LABS[n] / "lesson.json").read_text(encoding="utf-8"))
    mode = "LIVE SIU" if record["mode"] == "live" else "OFFLINE EXERCISE"
    variant = "Changed input" if record["scenario"] == "change" else "First run"
    rows = "".join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>'
                   for k, v in record["metrics"].items())
    note = ("Live model measurements. Check the completed requests before scoring."
            if record["mode"] == "live" else
            "Local fixtures only. No request was sent to the gateway.")
    usage = ""
    if record["calls"]:
        usage = '<h2>Completed model calls</h2><ol>'
        for c in record["calls"]:
            usage += (f'<li>{esc(c["model"])} · {esc(c["seconds"])} seconds · '
                      f'{esc(c["tokens"] if c["tokens"] is not None else "unreported")} tokens</li>')
        usage += "</ol>"
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lab {n} | {esc(meta['title'])}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;color:#201d26;background:white;font:18px/1.35 "Segoe UI",Arial,sans-serif}}
main{{max-width:760px;margin:auto;padding:22px 28px;border-top:7px solid #650e33}}
header{{font-size:16px;letter-spacing:.07em;color:#650e33;font-weight:700}}
h1{{margin:8px 0 4px;font:700 29px/1.16 Georgia,serif}}p{{margin:8px 0}}
table{{width:100%;border-collapse:collapse;table-layout:fixed;text-align:left}}
th,td{{padding:7px 10px;border-bottom:1px solid #cbc7ca;overflow-wrap:anywhere;vertical-align:top}}
th{{width:35%;font-weight:600}}td{{font-variant-numeric:tabular-nums}}
tr:nth-child(odd){{background:#f5f2f3}}
caption{{text-align:left;color:#095560;font-weight:700;padding:7px 0}}
footer{{color:#47434d;font-size:16px;margin-top:14px}}
@media(max-width:520px){{main{{padding:16px}}body{{font-size:16px}}h1{{font-size:25px}}}}
</style><main><header>SIU &nbsp; / &nbsp; S05 &nbsp; / &nbsp; LAB {n} &nbsp; &nbsp; {mode}</header>
<h1>{esc(meta["title"])}</h1><p>{esc(meta['question'])}</p>
<table><caption>{variant} · {esc(record["source"])}.py</caption><tbody>{rows}</tbody></table>
{usage}<footer>{note}</footer></main></html>"""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", nargs="?", choices=list(LABS))
    switches = parser.add_mutually_exclusive_group()
    for name in ["models", "live", "change", "gate", "check"]:
        switches.add_argument("--" + name, action="store_true")
    for name in ["inject", "starter", "report"]:
        parser.add_argument("--" + name, action="store_true")
    a = parser.parse_args(argv)
    if a.check and (a.starter or a.report):
        parser.error("Use --check alone with a lab number.")
    if a.inject and not a.gate:
        parser.error("--inject requires --gate")
    if a.gate or a.models:
        if a.number or a.report or a.starter:
            parser.error("Run --gate or --models separately.")
    elif not a.number:
        parser.error("Choose a lab, for example 01.")
    try:
        if a.gate:
            ok = load_lab("09").gate_check(a.inject)
            print("PASS: offline release checks" if ok else "HOLD: offline release checks")
            return 0 if ok else 1
        if a.models:
            print("\n".join(Gateway(read_key()).models()))
            return 0
        if a.check:
            passed = True
            for change in (False, True):
                ref = evaluate(a.number, change=change)["metrics"]
                attempt = evaluate(a.number, change=change, starter=True)["metrics"]
                mismatch = sorted(k for k in set(ref) | set(attempt)
                                  if k not in ref or k not in attempt or ref[k] != attempt[k])
                print("Changed" if change else "Original",
                      "Review " + ", ".join(mismatch) if mismatch else "Match")
                passed = passed and not mismatch
            return 0 if passed else 1
        api = Gateway(read_key()) if a.live else None
        rec = evaluate(a.number, change=a.change, starter=a.starter, api=api)
        result = json.dumps(rec, indent=2, ensure_ascii=True, allow_nan=False)
        key = getattr(api, "_key", None)
        if key and key in result:
            raise GatewayError("Unexpected sensitive response. No report saved.")
        print(result)
        if a.report:
            folder = ROOT / "reports"
            folder.mkdir(exist_ok=True)
            mode = "live" if a.live else rec["scenario"]
            path = folder / f"{a.number}-{mode}-{rec['source']}.html"
            path.write_text(render(rec), encoding="utf-8")
            print("Open", path.relative_to(ROOT).as_posix(), file=sys.stderr)
        return 0
    except GatewayError as exc:
        print(f"API failure, no score: {exc}", file=sys.stderr)
        return 3
    except NotImplementedError:
        print("Starter unfinished. Edit the TODO in starter.py, save and rerun.", file=sys.stderr)
        return 4
    except (KeyError, IndexError, TypeError, OSError, ValueError, ImportError) as exc:
        print("No score. Check the input files, installation and response format.",
              type(exc).__name__, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
