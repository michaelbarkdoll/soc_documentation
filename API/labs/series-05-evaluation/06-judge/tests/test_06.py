import json

from runner import load_lab

x = load_lab("06")


def test_two_kinds_of_harm():
    before, after = x.run(), x.run(change=True)
    assert (before["Agreement"], before["False approvals"]) == ("4/6", "J2")
    assert (after["Agreement"], after["False approvals"]) == ("5/6", "none")
    assert before["False rejections"] == after["False rejections"] == "J5"


def test_invalid_is_never_a_match():
    refs = [{"id": "a", "human": "PASS"}, {"id": "b", "human": "FAIL"}]
    assert x.compare(refs, {"a": []})["invalid"] == ["a", "b"]
    assert x.parse('{"a":"FAIL","a":"PASS"}', refs) == {}
    assert x.parse('{"unknown":"PASS"}', refs) == {}
    assert x.parse('not JSON', refs) == {}


def test_blind_judge():
    rows = json.loads((x.DATA / "reviews.json").read_text(encoding="utf-8"))
    assert all(r["reason"] not in x.prompt(rows, True) for r in rows)
    assert '"human"' not in x.prompt(rows, False)

    class Mock:
        def chat(self, text, **settings):
            assert "correct citation" in text
            return '{"J1":"PASS"}'

    report = x.run(Mock(), change=True)
    assert report["Agreement"] == "1/6"
    assert report["Invalid IDs"] == "J2, J3, J4, J5, J6"


def test_completed_starter_uses_same_measurement(monkeypatch):
    student = load_lab("06", "starter")
    monkeypatch.setattr(student, "compare", x.compare)
    for changed in (False, True):
        assert student.run(change=changed) == x.run(change=changed)
