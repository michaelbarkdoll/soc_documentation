"""Run one local n8n practice profile. Keep the SIU key in Python."""
from pathlib import Path
import argparse
import os
import platform
import shutil
import subprocess
import sys
from threading import Thread

import bridge
from siu import connect

HOME = Path.home() / "siu-s02"
PIN = "2.50.9"
BASE = HOME / "tools"
PROFILE = HOME / "profiles" / "ticket-router"
PORT = 5742


def environment(profile=PROFILE, port=PORT):
    # No API keys, cloud settings or personal n8n settings in the child.
    keep = ("HOME", "USER", "USERNAME", "USERPROFILE", "HOMEDRIVE", "HOMEPATH",
            "PATH", "PATHEXT", "SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "TMP", "TEMP",
            "TMPDIR", "APPDATA", "LOCALAPPDATA", "PROGRAMFILES", "PROGRAMFILES(X86)",
            "PROGRAMDATA", "COMSPEC", "LANG", "LC_ALL", "SHELL", "TERM", "TZ")
    env = {k: v for k, v in os.environ.items() if k.upper() in keep}
    if sys.platform == "linux":
        arch = {"x86_64": "x64", "aarch64": "arm64"}.get(platform.machine())
        node = HOME / f"node-v24.15.0-linux-{arch}" / "bin"
        lib = HOME / "runtime/lib"
        if (node / "node").is_file():
            env["PATH"] = str(node) + os.pathsep + env["PATH"]
        if (lib / "libstdc++.so.6").is_file():
            env["LD_LIBRARY_PATH"] = str(lib)
    url = f"http://127.0.0.1:{port}/"
    env.update(
        N8N_USER_FOLDER=str(profile.resolve()), N8N_PORT=str(port),
        N8N_HOST="127.0.0.1", N8N_LISTEN_ADDRESS="127.0.0.1",
        N8N_RUNNERS_BROKER_PORT=str(port+1), N8N_RUNNERS_BROKER_LISTEN_ADDRESS="127.0.0.1",
        N8N_EDITOR_BASE_URL=url, WEBHOOK_URL=url,
        N8N_DIAGNOSTICS_ENABLED="false", N8N_VERSION_NOTIFICATIONS_ENABLED="false",
        N8N_TEMPLATES_ENABLED="false", N8N_PERSONALIZATION_ENABLED="false",
        N8N_HIRING_BANNER_ENABLED="false", N8N_BLOCK_ENV_ACCESS_IN_NODE="true",
        N8N_COMMUNITY_PACKAGES_ENABLED="false", GENERIC_TIMEZONE="America/Chicago",
        EXECUTIONS_DATA_PRUNE="true", EXECUTIONS_DATA_MAX_AGE="24",
    )
    if os.name != "nt":
        env["N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS"] = "true"
    return env


def tools(env, install=False, root=BASE):
    node = shutil.which("node", path=env["PATH"])
    if not node or not subprocess.check_output([node, "--version"], env=env, text=True).startswith("v24."):
        raise SystemExit("Use Node.js 24 in this terminal. See step 2.")
    script = root / "node_modules/n8n/bin/n8n"
    if install and not script.exists():
        npm = shutil.which("npm.cmd" if os.name == "nt" else "npm", path=env["PATH"])
        if not npm:
            raise SystemExit("Install npm with Node.js first.")
        root.mkdir(parents=True, exist_ok=True)
        install_result = subprocess.run(
            [npm, "install", "--prefix", str(root), "--save-exact",
             "--no-audit", "--no-fund", "n8n@" + PIN], env=env)
        if install_result.returncode:
            raise SystemExit("Installation stopped. Check the npm message above, then retry step 2.")
    if not script.is_file():
        raise SystemExit("Install the lab tools with editor.py --install. See step 2.")
    exe = [node, str(script)]
    version = subprocess.check_output(exe + ["--version"], env=env, text=True).strip().splitlines()[-1]
    if version != PIN:
        raise SystemExit("A different n8n is in siu-s02/tools. Keep it and use a separate practice account.")
    print("Ready: Node.js 24 and n8n", PIN, flush=True)
    return exe


def start(exe, env, replay=False):
    client = None
    print("Live uses up to 8 SIU requests for the supplied examples. Repeated identical prompts use a session copy.")
    if not replay:
        answer = input("Type live for Qwen4 or press Enter for offline replay: ").strip().lower()
        if answer == "live":
            client = connect()
        elif answer:
            raise SystemExit("Unrecognized mode. Type live or press Enter by itself. No requests made.")
    print("Mode:", "Live Qwen4" if client else "Offline replay", flush=True)
    try:
        with bridge.server(client) as api:
            Thread(target=api.serve_forever, daemon=True).start()
            print("When the editor is ready, open", env["N8N_EDITOR_BASE_URL"], flush=True)
            print("Leave this terminal open. Press Ctrl+C here to finish.", flush=True)
            try:
                return subprocess.call(exe + ["start"], env=env)
            finally:
                api.shutdown()
    except OSError:
        raise SystemExit("Check the local editor and ports 5742, 5743 and 7422. See step 2.") from None
    finally:
        if client:
            client.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--install", action="store_true")
    choice.add_argument("--check", action="store_true")
    choice.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    env = environment()
    exe = tools(env, args.install)
    if not (args.check or args.install):
        PROFILE.mkdir(parents=True, exist_ok=True)
        try:
            raise SystemExit(start(exe, env, args.replay))
        except KeyboardInterrupt:
            pass
