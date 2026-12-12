import json

import pytest

from gateway import GatewayError
from runner import load_lab

x = load_lab("07")


def rows():
    return json.loads((x.DATA / "trials.json").read_text(encoding="utf-8"))


def test_paired_scores():
    result = x.run()
    assert result["low"] == "2/4 | 240 tokens | 1.20 s"
    assert result["high"] == "4/4 | 650 tokens | 2.60 s"
    assert result["xhigh"] == "3/4 | 1020 tokens | 4.60 s"


def test_failure_changes_every_denominator():
    changed = x.run(change=True)
    assert changed["Responses"] == "5/6" and changed["API errors"] == 1
    assert changed["Paired blocks"] == "1/2"
    assert changed["low"] == "1/2 | 115 tokens | 1.00 s"
    assert changed["xhigh"] == "2/2 | 500 tokens | 4.20 s"


def test_no_or_bad_block():
    assert x.paired(rows()[:2]) == []
    with pytest.raises(ValueError):
        x.paired(rows() + rows()[:1])
    with pytest.raises(ValueError):
        x.paired([dict(rows()[0], effort="medium")])


def test_live_mock_missing_usage_and_wrong_answer():
    class Mock:
        calls = []

        def chat(self, prompt, effort, **options):
            self.calls.append({"tokens": None, "seconds": 2, "level": effort})
            if len(self.calls) == 4:
                raise GatewayError("simulate failure")
            return "bad format" if effort == "low" else '{"T1":"A1","T2":"NONE"}'

    api = Mock()
    result = x.run(api)
    assert [r["level"] for r in api.calls] == [*x.LEVELS, *reversed(x.LEVELS)]
    assert result["low"] == "0/2 | n/a tokens | 2.00 s"
    assert result["high"] == "2/2 | n/a tokens | 2.00 s"
    assert result["API errors"] == 1


def test_completed_starter_uses_same_measurement(monkeypatch):
    student = load_lab("07", "starter")
    monkeypatch.setattr(student, "paired", x.paired)
    for changed in (False, True):
        assert student.run(change=changed) == x.run(change=changed)
