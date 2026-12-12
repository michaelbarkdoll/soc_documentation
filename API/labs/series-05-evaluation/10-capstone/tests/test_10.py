import json
from pathlib import Path

import pytest

from runner import load_lab

x = load_lab("10")


def test_frozen_versions_and_held_out_rows():
    x.verify_freeze()
    development = load_lab("09").read("development.json")
    a, b = x.assess()
    assert {r["question"] for r in development}.isdisjoint({r["question"] for r in b})
    assert [r["id"] for r in a] == [r["id"] for r in b]
    assert x.summary(a) == (7, 10, ["H7", "H8", "H9"])
    assert x.summary(b) == (9, 10, ["H7"])
    assert x.run()["Decision for B"] == "HOLD"


def test_frozen_change_detected(tmp_path):
    first = next(iter(json.loads((x.DATA / "freeze.json").read_text(encoding="utf-8"))))
    path = tmp_path / Path(first)
    path.parent.mkdir(parents=True)
    path.write_text("drift", encoding="utf-8")
    with pytest.raises(ValueError, match="Frozen"):
        x.verify_freeze(tmp_path)


def test_interval_and_missing_row():
    assert x.interval(0, 0) is None
    lo, hi = x.interval(9, 10)
    assert lo == pytest.approx(0.5958, abs=0.001)
    assert hi == pytest.approx(0.9821, abs=0.001)
    result = x.run(change=True)
    assert result["Decision for B"] == "HOLD"
    assert result["B missing results"] == "1/10"
    assert result["A then B hits"] == "7/10 then 9/9"
    assert result["Wins / losses / ties"] == "2 / 0 / 7"


def test_frozen_live_prompts_blind():
    class Mock:
        prompts = []

        def chat(self, text, **kwargs):
            assert '"reference"' not in text
            self.prompts.append(text)
            return "{}"

    api = Mock()
    result = x.run(api)
    assert len(set(api.prompts)) == 2
    assert result["A then B hits"] == "0/10 then 0/10"
    assert result["B missing results"] == "0/10"


def test_completed_starter_uses_same_measurement(monkeypatch):
    student = load_lab("10", "starter")
    monkeypatch.setattr(student, "interval", x.interval)
    for changed in (False, True):
        assert student.run(change=changed) == x.run(change=changed)
