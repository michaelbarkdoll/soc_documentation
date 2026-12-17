"""Firefly Relay bench. Every investigation happens in its own temporary folder."""
from hashlib import sha256
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
GAME = ROOT / "game"
EDITS = {
    "try_preset": {"glow": False, "input": "keyboard"},
    "disable_glow": {"glow": False, "input": "controller"},
}


def find_node():
    exe = shutil.which("node")
    if platform.system() == "Linux":
        arch = {"x86_64": "x64", "aarch64": "arm64"}.get(platform.machine())
        path = Path.home() / "siu-s02" / f"node-v24.15.0-linux-{arch}" / "bin/node"
        if path.is_file():
            exe = str(path)
    if not exe:
        raise SystemExit("Install Node.js 24 first. See step 2.")
    return exe


def result_text(value):
    return "PASS" if value else "FAIL"


class Lab:
    def __init__(self, case="club"):
        if case not in ("club", "encore"):
            raise ValueError("Unknown practice build")
        self.case = case
        self.original = (GAME / "original.json").read_bytes()
        if json.loads(self.original) != {"glow": True, "input": "controller"}:
            raise ValueError("Start with the original practice settings.")
        self.assets = ["title"] if case == "club" else []
        self.folder = TemporaryDirectory(prefix="firefly-")
        self.path = Path(self.folder.name) / "settings.json"
        self.path.write_bytes(self.original)
        self.permission = None
        self.used = 0
        self.revision = 0
        self.latest = None

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.folder.cleanup()

    def version(self):
        return f"{self.case}-{self.revision}-" + sha256(self.path.read_bytes()).hexdigest()[:8]

    def test(self):
        settings = json.loads(self.path.read_bytes())
        if settings not in [json.loads(self.original), *EDITS.values()]:
            raise ValueError("Unexpected settings")
        version = self.version()
        data = json.dumps({"settings": settings, "assets": self.assets})
        child_env = {k: v for k, v in os.environ.items() if k.upper() in
                     ("SYSTEMROOT", "PATH", "TEMP", "TMP", "TMPDIR", "WINDIR", "LANG")}
        completed = subprocess.run([find_node(), str(GAME / "check.cjs")], input=data,
                                   text=True, capture_output=True, timeout=12, check=True,
                                   env=child_env)
        result = json.loads(completed.stdout)
        result["version"] = version
        self.latest = dict(result)
        return result

    def summary(self, result):
        return ("Menu " + result_text(result["menu"]) +
                ", controller " + result_text(result["pad"]))

    def log(self):
        return self.test()["log"]

    def settings(self):
        return json.dumps(json.loads(self.path.read_bytes()), sort_keys=True)

    def input_line(self):
        code = (GAME / "engine.js").read_text(encoding="utf-8")
        return next(line.strip() for line in code.splitlines() if 'device === "pad"' in line)

    def effect(self):
        return "Glow asset present." if "glow" in self.assets else "Glow asset missing."

    def authorize(self, action, version):
        if action not in EDITS or version != self.version():
            raise ValueError("Expired approval")
        self.permission = (action, version)

    def edit(self, action):
        approved = self.permission
        self.permission = None
        if approved != (action, self.version()) or self.used >= 2 or action not in EDITS:
            raise ValueError("Edit lacks current approval or budget")
        self.used += 1
        self.revision += 1
        self.latest = None
        self.path.write_text(json.dumps(EDITS[action]), encoding="utf-8")
        return self.settings()

    def qualifies(self, result):
        return (result == self.latest and result.get("version") == self.version()
                and result.get("menu") is True and result.get("pad") is True
                and result.get("playable") is True)

    def restore(self):
        self.permission = None
        self.latest = None
        self.revision += 1
        self.path.write_bytes(self.original)
        if self.path.read_bytes() != self.original:
            raise RuntimeError("Restore failed")
        return "Original settings verified."


if __name__ == "__main__":
    with Lab() as lab:
        original = lab.test()
        print("Original:", lab.summary(original))
        print("Log:", original["log"])
