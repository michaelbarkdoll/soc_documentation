"""Run the SIU S06 sandbox on a dedicated, trusted Linux host. Python 3.10+."""
import argparse
import http.client
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parent
PROJECT = "siu-s06"
SERVICES = {"proxy": (18633, "/health/liveliness"), "client": (18632, "/health")}
ENV = {k: v for k, v in os.environ.items() if k in {
    "DOCKER_HOST", "DOCKER_CONFIG", "PATH", "HOME", "XDG_RUNTIME_DIR", "LANG", "TERM"
}}
ENV.update(COMPOSE_DISABLE_ENV_FILE="1", DOCKER_BUILDKIT="1")


def run(*args, data=None, timeout=120):
    # No credentials in arguments or Docker's environment or metadata.
    result = subprocess.run(["docker", *args], cwd=ROOT, env=ENV, input=data,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
    if result.returncode:
        raise RuntimeError(f"Docker step {args[0]} failed. Check the Linux daemon, "
                           "Compose v2 and Buildx. See stack/README.md.")
    return result.stdout.decode("utf-8").strip()


def compose(*args, **kw):
    return run("compose", "--env-file", "/dev/null", "--project-name", PROJECT,
               "-f", str(ROOT / "compose.yaml"), *args, **kw)


def validate_host():
    if sys.platform != "linux" or not ENV.get("DOCKER_HOST", "unix://").startswith("unix://"):
        raise RuntimeError("Use a dedicated Linux host with a local Docker socket.")
    if "DOCKER_HOST" not in ENV:
        url = run("context", "inspect", "--format", "{{.Endpoints.docker.Host}}")
        if not url.startswith("unix://"):
            raise RuntimeError("Refusing a remote Docker context.")
    # A loopback relay is optional in a campus lab with controlled egress.
    if os.environ.get("S06_RELAY_PORT"):
        port = int(os.environ["S06_RELAY_PORT"])
        if not 1024 <= port <= 65535:
            raise RuntimeError("Invalid local relay port.")
        ENV["S06_RELAY_PORT"] = str(port)
        ENV["S06_HTTPS_PROXY"] = f"http://127.0.0.1:{port}"
    # Stop rather than touching a different Compose project with a matching name.
    ids = run("ps", "-aq", "--filter", f"label=com.docker.compose.project={PROJECT}").splitlines()
    for ident in ids:
        labels = json.loads(run("inspect", "-f", "{{json .Config.Labels}}", ident))
        if (labels.get("edu.siu.lab") != "s06-infrastructure" or
                labels.get("com.docker.compose.service") not in SERVICES):
            raise RuntimeError("Unrelated containers use this project name. Use a fresh host.")
    return ids


def credentials():
    token, key = os.environ.get("S06_TOKEN", ""), os.environ.get("SIU_AI_KEY", "").strip()
    if not key or len(key) > 4096 or not key.isascii() or any(c.isspace() for c in key):
        raise RuntimeError("Set SIU_AI_KEY from a private prompt.")
    if not re.fullmatch(r"sk-[0-9a-f]{64}", token) or token == key:
        raise RuntimeError("Generate a separate S06_TOKEN as shown in stack/README.md.")
    return json.dumps({"SIU_AI_KEY": key, "S06_TOKEN": token}).encode("utf-8")


def check(service):
    port, path = SERVICES[service]
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
    try:
        conn.request("GET", path)
        with conn.getresponse() as res:
            return res.status
    except (OSError, http.client.HTTPException):
        return 0
    finally:
        conn.close()


def snapshot():
    codes = {s: check(s) for s in SERVICES}
    for s, code in codes.items():
        print(f"{s} 127.0.0.1:{SERVICES[s][0]} HTTP {code or 'unavailable'}")
    for s in SERVICES:
        uid = compose("exec", "-T", s, "id", "-u")
        if uid != "10001":
            raise RuntimeError("Incorrect container user. Check the Dockerfile and compose.yaml.")
        print(f"{s} UID {uid}")
    port = compose("exec", "-T", "client", "printenv", "S06_PROXY_PORT")
    print(f"client configured_port={port}")
    return codes


def deploy(action, ids):
    data = credentials()
    full = action == "up"
    if full and ids:
        raise RuntimeError("This lab is already deployed. Use status, rollback or down.")
    if not full and (len(ids) != 2 or check("proxy") != 200):
        raise RuntimeError("Start both services before changing client configuration.")
    if full:
        for port, _ in SERVICES.values():
            with socket.socket() as s:
                if s.connect_ex(("127.0.0.1", port)) == 0:
                    raise RuntimeError(f"Port {port} is occupied. Use a dedicated host.")
        print("Building the two lab images. The initial installation can take several minutes.", flush=True)
        compose("build", timeout=1800)
    broken = action == "break"
    ENV["S06_PROXY_PORT"] = "18639" if broken else "18633"
    for svc in (["proxy", "client"] if full else ["client"]):
        compose("up", "-d", "--force-recreate", "--no-build", "--no-deps", "--pull", "never", svc)
        compose("exec", "-T", svc, "python", "-B", "bootstrap.py", "send", data=data)
        want = 503 if svc == "client" and broken else 200
        for _ in range(100):
            if check(svc) == want:
                break
            time.sleep(1)
        else:
            raise RuntimeError(f"{svc} failed its readiness check. See stack/README.md.")
    if snapshot() != {"proxy": 200, "client": 503 if broken else 200}:
        raise RuntimeError("Unexpected readiness result.")
    if broken:
        print("Expected local fault. Compare configured_port to the proxy port. Use rollback next.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["up", "status", "break", "rollback", "down"])
    action = parser.parse_args().action
    ids = validate_host()
    if action == "down":
        if ids:
            compose("down", "--timeout", "15")
        if validate_host():
            raise RuntimeError("Lab containers remain. Check the siu-s06 project.")
        print("No siu-s06 containers remain. The shared Docker cache and vLLM are unchanged.")
    elif action == "status":
        if len(ids) != 2:
            raise RuntimeError("The two lab containers are not running. Use up first.")
        if snapshot() != {"proxy": 200, "client": 200}:
            return 1
    else:
        deploy(action, ids)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, OSError, subprocess.TimeoutExpired, ValueError) as exc:
        print(str(exc) if isinstance(exc, RuntimeError) else
              "Unable to control the local stack. See stack/README.md.", file=sys.stderr)
        sys.exit(2)
