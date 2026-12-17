"""Compare the current labs with the www2 release and run offline starter checks."""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
DOWNLOADS = ROOT.parent / "downloads"
PROJECTS = ROOT / "scenarios"
SITE = ROOT / "www2"

# Expected observations from the starters, including the problems students fix.
CASES = [
    ("Code-Explainer", ["route.py"], "main.py"),
    ("Backlog", ["classify.py"], "My print job says Paused."),
    ("Ticket-Router", ["check_project.py", "examples/with-policy.json"], "PASS · wires"),
    ("Game-Recovery", ["sandbox.py"], "Original: Menu FAIL, controller PASS"),
    ("Campus-Assistant", ["assistant.py"], "R1 | active |"),
    ("Assistant-Tests", ["evaluate.py"], "Selected: P1 P2 Q1 Q2 Q3 Q4 Q5 Q6"),
    ("Service-Desk", ["service.py"], "Within 4 seconds: 2 of 6"),
    ("Ticket-Adapter", ["adapt.py"], "Overlap | threads 1, 2, 3"),
]


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def verify_site():
    entries = (ROOT / "www2.sha256").read_text(encoding="ascii").splitlines()
    expected = {}
    for line in entries:
        digest, name = line.split("  ", 1)
        require(name not in expected, f"Duplicate manifest entry: {name}")
        expected[name] = digest
    files = {p.relative_to(ROOT).as_posix(): p for p in SITE.rglob("*") if p.is_file()}
    require(len(files) == 328 and files.keys() == expected.keys(),
            f"Check the site inventory: {files.keys() ^ expected.keys()}")
    for name, path in files.items():
        require(sha256(path.read_bytes()).hexdigest() == expected[name], f"Changed: {name}")
    print(f"{len(files)} site files match the release manifest.")


def verify_project(number, name):
    folder = PROJECTS / ("SIU-" + name)
    filename = folder.name + ".zip"
    web = SITE if number == 0 else SITE / "projects"
    archive = DOWNLOADS / filename
    require(archive.read_bytes() == (web / "downloads" / filename).read_bytes(),
            f"{filename} differs from the website ZIP.")
    with ZipFile(archive) as z:
        names = z.namelist()
        require("START-HERE.html" in names and len(names) == len(set(names)),
                f"Check the file list in {filename}.")
        files = {p.relative_to(folder).as_posix(): p for p in folder.rglob("*")
                 if p.is_file() and "__pycache__" not in p.parts}
        require(set(names) == files.keys(),
                f"Project and ZIP differ for {name}: {set(names) ^ files.keys()}")
        for member, path in files.items():
            require(z.read(member) == path.read_bytes(), f"Changed: {path}")
            if member.endswith(".json"):
                json.loads(path.read_bytes())
            elif member.endswith(".py"):
                compile(path.read_bytes(), str(path), "exec")
    return folder


def main():
    verify_site()
    names = {"SIU-" + name + ".zip" for name, _, _ in CASES}
    require({p.name for p in DOWNLOADS.glob("*.zip")} == names, "Check the eight ZIP names.")
    env = {k: v for k, v in os.environ.items() if k.upper() in
           {"PATH", "SYSTEMROOT", "TEMP", "TMP", "TMPDIR", "WINDIR", "LANG", "HOME",
            "USERPROFILE", "HOMEDRIVE", "HOMEPATH", "PATHEXT", "COMSPEC"}}
    for number, (name, args, expected) in enumerate(CASES):
        folder = verify_project(number, name)
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", *args],
                                cwd=folder, env=env, timeout=40, check=True,
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                encoding="utf-8")
        require(expected in result.stdout, f"Scenario {number} expected {expected!r}.")
        print(f"Scenario {number} ({name}) passed ZIP, source and starter checks.")


if __name__ == "__main__":
    main()
