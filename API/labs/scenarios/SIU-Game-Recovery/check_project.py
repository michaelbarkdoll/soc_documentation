"""Check your agent on the club and encore cases with no API key."""
from contextlib import redirect_stdout
from io import StringIO

from agent import build, recommend, CHECK_FILE_FIRST
from recovery import investigate
from sandbox import Lab


def verify(condition, hint):
    if not condition:
        raise SystemExit("Check " + hint)


def test():
    verify(CHECK_FILE_FIRST, "the file-first rule in step 6.")
    for menu, pad in [(True, False), (True, True), (False, True), (False, False)]:
        verify(recommend({"menu": menu, "pad": pad}) is (menu and pad), "recommend in step 4.")
    verify(not recommend({"menu": True}), "how recommend handles an absent controller test.")
    for case, rule, decision, expected in [
        ("club", False, False, "declined"),
        ("club", False, True, "Ready"),
        ("club", True, True, "Ready"),
        ("encore", True, True, "limit reached"),
    ]:
        with Lab(case) as lab, redirect_stdout(StringIO()):
            result = investigate(lab, build, recommend, rule, approve=lambda change: decision)
            verify(expected in result["result"], "the edges in build and after_restore.")
            if expected == "Ready":
                verify(lab.qualifies(lab.latest), "that both fresh tests passed.")
                verify(lab.used == (1 if rule else 2), "the edit count.")
            else:
                verify(lab.path.read_bytes() == lab.original, "the original settings after a stop.")
                verify(lab.used == (0 if not decision else 2), "the approval and edit limit.")
    print("PASS · decline, two recoveries and the unresolved case")


if __name__ == "__main__":
    test()
