"""Offline CI and optional operator-run acceptance checks. No credentials are printed."""
import argparse
from contextlib import contextmanager
import http.client
from importlib.metadata import version
import json
import os
import platform
import re
import runpy
import sys
import threading
from urllib.parse import urlencode
from unittest.mock import patch

from run import LABS, ROOT, credentials, evaluate, explain
from workshop import make_server

WORK = ROOT / ".s04" / "checks"
EXPECTED = {
    1: {"Matches": ("1/2", "1/3"), "Questions": (2, 3)},
    2: {"Sources": (3, 4), "Summaries checked": (3, 4), "Fact matches": ("3/3", "4/4")},
    3: {"Overlap": (0, 4), "Chunks": (5, 7), "Complete chunks": (1, 2)},
    4: {"Reopened": (4, 4), "Rebuilt": ("no", "yes"), "Dimensions": (2560, 2560)},
    5: {"k": (1, 2), "Keyword": (0.667, 1.0), "Dense": (1.0, 1.0), "Hybrid": (1.0, 1.0)},
    6: {"Candidates": (3, 3), "Top source": ("LOAN@1", "ROOM@1")},
    7: {"Answered": (1, 0), "Declined": (0, 1), "Supported citations": (1, 0)},
    8: {"Role": ("student", "staff"), "Answered": (1, 2), "Restricted results": (0, 0), "Restricted prompts": (0, 0)},
    9: {"Revision": (1, 2), "Active": (4, 3), "Removed": (0, 2), "Stale hits": (0, 0)},
    10: {"k": (1, 3), "Recall@k": (1, 1), "Citation support": ("3/3", "3/3"), "Declined": (2, 2), "Restricted results": (0, 0), "Restricted prompts": (0, 0)},
}


@contextmanager
def server_for(n, mode, live=False):
    with make_server(n, live, mode, WORK) as server:
        t = threading.Thread(target=server.serve_forever, args=(0.05,), daemon=True)
        t.start()
        try:
            yield server
        finally:
            server.shutdown()
            t.join()


def request(server, status, token=None, variant="base"):
    host, port = server.server_address
    conn = http.client.HTTPConnection(host, port, timeout=600)
    try:
        if token is None:
            conn.request("GET", "/")
        else:
            conn.request("POST", "/run", urlencode({"token": token, "variant": variant}),
                         {"Origin": server.url, "Content-Type": "application/x-www-form-urlencoded"})
        response = conn.getresponse()
        body = response.read().decode("utf-8")
        assert response.status == status, (response.status, re.findall(r'role="alert".*?<p>([^<]+)', body))
        return body
    finally:
        conn.close()


def start(server, live):
    html = request(server, 200)
    assert ("Live SIU" if live else "Offline fixtures") in html
    assert "Run example" in html and "Try the change" in html
    return re.search('name="token" value="([^"]+)"', html)[1]


def offline(n, mode="solved"):
    from boundaries import verify_boundaries
    verify_boundaries(n)
    count = runpy.run_path(str(LABS[n] / "tests.py"))["check"](mode)
    # Any attempted SIU connection during a fixture run is a test failure.
    with patch("campus.siu.Gateway._request", side_effect=AssertionError("Unexpected network")):
        with server_for(n, mode) as server:
            token = start(server, False)
            request(server, 403, "invalid")
            request(server, 400, token, "unknown")
            for j, variant in enumerate(("base", "change")):
                html = request(server, 200, token, variant)
                result = server.last_result
                assert result["passed"] and not result["calls"] and result["rows"] and result["trace"]
                assert "Inspect the trace" in html and "<th scope=" in html
                assert ("Changed run" if j else "First run") in html
                for key, expected in EXPECTED[n].items():
                    assert result["metrics"][key] == expected[j], (n, variant, key, result["metrics"][key])
        demo = evaluate(n, False, "base", "reference", WORK)
        assert demo["passed"] and not demo["calls"]
        assert all(demo["metrics"][k] == v[0] for k, v in EXPECTED[n].items())
    print(f"{n:02} PASS offline demo, {mode} {count} cases, UI base/change, boundary and errors 403/400", flush=True)


def live_run(n, variant):
    with server_for(n, "solved", True) as server:
        token = start(server, True)
        request(server, 200, token, variant)
        result = server.last_result
        assert result["passed"] and result["trace"] and result["rows"]
        routes = [c["route"] for c in result["calls"]]
        required = {1: "chat/completions", 2: "chat/completions", 3: "embeddings",
                    4: "embeddings", 5: "embeddings", 6: "rerank", 7: "chat/completions",
                    8: "chat/completions", 9: "embeddings", 10: "chat/completions"}
        assert "/v1/" + required[n] in routes
        if n >= 6:
            assert "/v1/embeddings" in routes
        if n >= 7:
            assert "/v1/chat/completions" in routes
        if n == 10:
            assert "/v1/rerank" in routes
        assert set(routes) <= {"/v1/embeddings", "/v1/rerank", "/v1/chat/completions", "/v1/models"}
        if n in (8, 10):
            for key in ("Restricted results", "Restricted prompts"):
                assert result["metrics"][key] == 0
        if n == 9:
            assert result["metrics"]["Stale hits"] == 0
        print(f"{n:02} PASS live {variant}", ",".join(routes), json.dumps(result["metrics"]), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--live", action="store_true", help="also run one live UI experiment per lab")
    p.add_argument("--change", action="store_true", help="use the second case for all live experiments")
    p.add_argument("--only", type=int, nargs="+", choices=range(1, 11))
    args = p.parse_args()
    if not __debug__:
        raise RuntimeError("Tests require assertions. Remove -O.")
    print(platform.system(), sys.version.split()[0], "Chroma", version("chromadb"), "pypdf", version("pypdf"))
    assert sorted(LABS) == list(range(1, 11))
    assert version("chromadb") == "1.5.5" and version("pypdf") == "6.8.0"
    if args.live:
        if not sys.stdin.isatty() and not os.environ.get("SIU_AI_KEY"):
            os.environ["SIU_AI_KEY"] = sys.stdin.readline().strip()
        credentials()
    errors = []
    for n in args.only or sorted(LABS):
        try:
            offline(n)
            if args.live:
                live_run(n, "change" if args.change else "base")
        except Exception as exc:
            where = exc.__traceback__
            while where.tb_next:
                where = where.tb_next
            print(f"{n:02} FAIL {type(exc).__name__} at {os.path.basename(where.tb_frame.f_code.co_filename)}:{where.tb_lineno}",
                  explain(exc), flush=True)
            errors.append(n)
    if errors:
        raise SystemExit("Failed labs " + str(errors))
    print("All selected checks passed.", flush=True)


if __name__ == "__main__":
    main()
