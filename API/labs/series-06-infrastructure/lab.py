"""Run one Series 6 lab. No options means local fixtures only."""
import argparse
import json
import runpy
import sys
from operations import experiment, fixture, folder, LABS
import gateway


def practice(n, student=False):
    spec = fixture(n)
    name = "starter.py" if student else "solved.py"
    decide = runpy.run_path(str(folder(n) / name))["decide"]
    for label, answer in zip(("base", "change", "edge"), spec["expected"]):
        data = spec["base"] | spec[label]
        try:
            got = decide(data)
        except NotImplementedError:
            raise SystemExit(f"Complete decide(d) in {folder(n).name}/starter.py, then try again.")
        if type(answer) is not type(got) or answer != got:
            raise SystemExit(f"{label} failed. Expected {answer!r}, received {got!r}.")
        print(f"{label}: {got!r} passed")
    print("3/3 checks passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab", choices=[name[:2] for name in LABS])
    group = parser.add_mutually_exclusive_group()
    for option, note in [
        ("offline", "run the base fixture"), ("change", "change one input"),
        ("error", "demonstrate a local failure"), ("web", "open the offline web server"),
        ("dashboard", "sample local services for Lab 08"),
        ("student", "test your starter.py"), ("solved", "test the reference function"),
        ("test", "run this lab's offline suite"), ("live", "run the SIU probe"),
        ("models", "check for both SIU models"), ("stack", "run the local service comparison"),
        ("health-server", argparse.SUPPRESS)]:
        group.add_argument("--" + option, action="store_true", help=note)
    args = parser.parse_args()
    n = args.lab
    if args.health_server:
        if n != "02" or sys.platform != "linux":
            parser.error("Use this option only in the Linux client container.")
        return gateway.service()
    if args.dashboard:
        if n != "08":
            parser.error("Use --dashboard only with Lab 08.")
        from web import dashboard
        with dashboard() as app:
            print("Local metrics at http://127.0.0.1:18631/  Press Ctrl+C to stop.", flush=True)
            app.serve_forever()
    elif args.web:
        from web import server
        with server(n) as app:
            print("Offline practice at http://127.0.0.1:18630/  Press Ctrl+C to stop.", flush=True)
            app.serve_forever()
    elif args.test:
        from checks import run_tests
        run_tests([n])
    elif args.student or args.solved:
        practice(n, args.student)
    elif args.live or args.stack or args.models:
        if args.models:
            values = gateway.discover(gateway.credential("SIU_AI_KEY"))
        elif args.stack:
            values = gateway.stack(n)
        else:
            values = gateway.live(n, gateway.credential("SIU_AI_KEY"))
        print(json.dumps(values, indent=2))
        if args.models and not all(values.values()):
            raise SystemExit("A required model was not listed. Check your assigned access.")
    else:
        mode = "error" if args.error else "change" if args.change else "run"
        data, fields, explain = experiment(n, mode)
        print(f"Lab {n} | Offline practice | {mode}")
        print(json.dumps(data))
        for label, value in fields.items():
            print(f"{label}: {value}")
        print(explain)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except KeyboardInterrupt:
        print("Stopped.")
    except gateway.ProbeError as exc:
        raise SystemExit(str(exc)) from None
    except (IndexError, KeyError, ValueError, TypeError, ArithmeticError, OSError):
        raise SystemExit("Invalid input or unavailable service. Check the fixture, host and lab instructions.") from None
