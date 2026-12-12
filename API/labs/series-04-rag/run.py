"""Series 4 student launcher. Use --help for terminal, browser and check modes."""
import argparse
import getpass
import json
import os
from pathlib import Path
import runpy
import sys
import warnings

ROOT = Path(__file__).resolve().parent
LABS = {int(f.name[:2]): f for f in ROOT.glob("[01][0-9]-*") if f.is_dir()}


def credentials():
    if os.environ.get("SIU_AI_KEY", "").strip():
        return
    if not sys.stdin.isatty():
        raise ValueError("Live mode needs SIU_AI_KEY or an interactive terminal.")
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        try:
            key = getpass.getpass("SIU key (hidden, this process only): ").strip()
        except getpass.GetPassWarning:
            raise ValueError("Use a terminal that supports hidden input.") from None
    if not key:
        raise ValueError("No SIU key entered.")
    os.environ["SIU_AI_KEY"] = key


def lesson(n):
    return json.loads((LABS[n] / "lesson.json").read_text(encoding="utf-8"))


def evaluate(n, live, variant, mode, work):
    import engine
    if variant not in ("base", "change") or n not in LABS:
        raise ValueError("Choose a listed lab and experiment.")
    rule = None
    if mode in ("starter", "solved"):
        rule = runpy.run_path(str(LABS[n] / (mode + ".py")))["rule"]
    folder = work / f"{n:02d}" / ("live" if live else "offline")
    folder.mkdir(parents=True, exist_ok=True)
    return engine.run(n, live, variant, folder, rule=rule)


def explain(error):
    from campus.siu import GatewayError
    if isinstance(error, GatewayError):
        return str(error)
    if isinstance(error, NotImplementedError):
        return "Complete rule in starter.py, save and restart. Remove --student to see the demo."
    if isinstance(error, ModuleNotFoundError):
        return "Install requirements.txt using the same Python interpreter as run.py."
    if isinstance(error, (FileNotFoundError, PermissionError)):
        return "Check the extracted campus files and write access to .s04."
    if isinstance(error, (ValueError, AssertionError, IndexError, TypeError, KeyError)):
        return "Check the rule, fixture and returned data. Run the offline tests for this lab."
    return "Run the offline test and check the setup instructions. No live fallback was used."


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("lab", nargs="?", type=int, choices=sorted(LABS), help="lab number 01 to 10")
    cli.add_argument("--live", action="store_true", help="use SIU instead of offline fixtures")
    cli.add_argument("--web", action="store_true", help="serve this experiment on this computer")
    cli.add_argument("--check", action="store_true", help="verify SIU models and all three routes")
    cli.add_argument("--test", action="store_true", help="check rules, both fixtures and web form offline")
    cli.add_argument("--change", action="store_true", help="run the second experiment")
    group = cli.add_mutually_exclusive_group()
    group.add_argument("--student", action="store_true", help="use your starter.py rule")
    group.add_argument("--solved", action="store_true", help="use the worked solved.py rule")
    args = cli.parse_args()
    mode = "starter" if args.student else "solved" if args.solved else "reference"
    if args.check:
        if args.lab or any([args.test, args.web, args.change, args.student, args.solved]):
            cli.error("Use run.py --check by itself.")
        credentials()
        import engine
        result = engine.check()
    else:
        if not args.lab:
            cli.error("Enter a lab number such as 01.")
        if args.test:
            if args.web or args.live or args.change:
                cli.error("Use --test alone or with --student or --solved.")
            from verify import offline
            offline(args.lab, "starter" if args.student else "solved")
            return 0
        if args.live:
            credentials()
        if args.web:
            from workshop import serve
            serve(args.lab, args.live, mode, ROOT / ".s04", args.change)
            return 0
        result = evaluate(args.lab, args.live, "change" if args.change else "base",
                          mode, ROOT / ".s04")
        print("SIU live" if args.live else "Offline fixtures", "|", result["title"])
    print(json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nStopped.")
    except (ValueError, EOFError) as exc:
        print(str(exc) if str(exc).startswith(("No SIU", "Live mode", "Use a terminal"))
              else explain(exc), file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        print(explain(exc), file=sys.stderr)
        sys.exit(1)
