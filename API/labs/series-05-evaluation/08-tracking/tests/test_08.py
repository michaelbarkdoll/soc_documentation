import json

import pytest

from runner import load_lab

x = load_lab("08")


def test_projection_and_guard(monkeypatch):
    monkeypatch.setenv("SIU_AI_KEY", "LOCAL-TEST-CANARY")
    assert "SIU_AI_KEY" not in x.environment()
    row = json.loads((x.HERE / "data" / "example.json").read_text(encoding="utf-8"))
    row.update(selected="A1", version="B", source="replay", version_hash=x.digest("B"))
    safe = x.project(row)
    assert len(safe) == 7 and safe["correct"] == 1
    assert not {"question", "reference", "review_note", "responses"} & set(safe)
    with pytest.raises(ValueError):
        x.record(dict(safe, selected="unexpected text"))
    with pytest.raises(ValueError):
        x.record(dict(safe, extra=1))


def test_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setattr(x, "STORE", tmp_path)
    monkeypatch.setenv("SIU_AI_KEY", "LOCAL-TEST-CANARY")
    recorded = x.run(change=True)
    assert recorded["Run read back"] == "replay-B"
    assert recorded["Trace read back"] == "score-selector"
    assert recorded["Exact match"] == "1/1"
    assert (tmp_path / "runs.db").is_file()
    for path in tmp_path.rglob("*"):
        if path.is_file():
            raw = path.read_bytes()
            for value in (b"DEMO-NOTE-OMIT", b"LOCAL-TEST-CANARY", b"I need access from"):
                assert value not in raw


def test_unapproved_text_does_not_reach_logger(monkeypatch):
    class Mock:
        def chat(self, *args, **kwargs):
            return '{"T1":"Private phrase"}'

    def stub(safe):
        assert safe["selected"] == "INVALID" and "Private phrase" not in str(safe)
        return {"trace": "score-selector", "run": "test"}

    monkeypatch.setattr(x, "record", stub)
    assert x.run(Mock())["Exact match"] == "0/1"


def test_completed_starter_uses_same_measurement(monkeypatch):
    student = load_lab("08", "starter")
    monkeypatch.setattr(student, "project", x.project)
    # Compare the projection without saving any practice runs.
    def memory_record(safe):
        assert len(safe) == 7
        return {"trace": "score-selector", "run": safe["source"] + "-" + safe["version"]}

    monkeypatch.setattr(x, "record", memory_record)
    monkeypatch.setattr(student, "load_lab", lambda number: x)
    for changed in (False, True):
        assert student.run(change=changed) == x.run(change=changed)
