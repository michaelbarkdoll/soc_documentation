"""Select a few safe fields before any run or trace begins."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from runner import load_lab

HERE = Path(__file__).resolve().parent
STORE = HERE / ".tracking"


def project(row):
    """Make a new record from approved fields, never a copy of the raw row."""
    return {
        "case_id": row["case_id"],
        "version": row["version"],
        "dataset": row["dataset"],
        "source": row["source"],
        "selected": row["selected"],
        "correct": int(row["selected"] == row["reference"]),
        "version_hash": row["version_hash"],
    }


def record(fields):
    """Fail closed before crossing the boundary into MLflow."""
    allowed = {"case_id": ("T1",), "version": ("A", "B"), "dataset": ("remote-1",),
               "source": ("replay", "Qwen4-35B-A3B-128K"),
               "selected": ("A1", "A2", "NONE", "INVALID"), "correct": (0, 1)}
    if (set(fields) != set(allowed) | {"version_hash"}
            or any(fields[name] not in choices for name, choices in allowed.items())
            or type(fields["correct"]) is not int
            or fields["version_hash"] not in {digest(v) for v in ("A", "B")}):
        raise ValueError("Check the approved fields in project before logging.")
    # Isolate MLflow from the student process, active experiment and key.
    result = subprocess.run(
        [sys.executable, "-B", str(HERE / "tracker.py"), "write", str(STORE)],
        input=json.dumps(fields), text=True, capture_output=True, timeout=120,
        env=environment(),
    )
    if result.returncode != 0:
        raise ValueError("Cannot log locally. Check MLflow setup and .tracking permissions.")
    return json.loads(result.stdout)


def environment():
    import os
    names = {"PATH", "SYSTEMROOT", "WINDIR", "TEMP", "TMP", "HOME", "USERPROFILE",
             "LANG", "LC_ALL", "TMPDIR", "COMSPEC", "LOCALAPPDATA", "APPDATA"}
    return {key: value for key, value in os.environ.items() if key.upper() in names}


def digest(version):
    # Hash the frozen selector specification. A and B share the original corpus.
    config = load_lab("09").read("versions.json")[version]
    return hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()


def run(api=None, change=False, score=project):
    row = json.loads((HERE / "data" / "example.json").read_text(encoding="utf-8"))
    version = "B" if change else "A"
    selected = row["responses"][version]
    if api is not None:
        gate = load_lab("09")
        case = {"id": row["case_id"], "question": row["question"]}
        choice = gate.live(api, [case], gate.read("versions.json")[version])[case["id"]]
        selected = choice if choice in ("A1", "A2", "NONE") else "INVALID"
    row.update(version=version, selected=selected, version_hash=digest(version),
               source="Qwen4-35B-A3B-128K" if api is not None else "replay")
    safe = score(row)
    if len(safe) < 7:
        return {"Version": version, "Recorded fields": 0, "Missing fields": 7 - len(safe),
                "Status": "Incomplete projection. No log."}
    receipt = record(safe)
    return {
        "Version": version,
        "Selection": selected,
        "Exact match": f"{safe['correct']}/1",
        "Trace read back": receipt["trace"],
        "Run read back": receipt["run"],
        "Recorded fields": len(safe),
        "Version hash": safe["version_hash"][:12],
        "Source": safe["source"],
    }
