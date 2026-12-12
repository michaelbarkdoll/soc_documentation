from runner import load_lab

x = load_lab("09")


def test_gate_detects_regression_even_above_accuracy_floor():
    assert x.gate_check()
    assert not x.gate_check(regression=True)
    assert x.run()["Exact selections"] == "7/7"
    r = x.run(change=True)
    assert r["Exact selections"] == "6/7" and r["G6 campus parking"] == "A1"
    assert 6 / 7 >= x.read("policy.json")["accuracy_floor"]


def test_missing_and_error_cannot_pass():
    rows, _ = x.check()
    policy = x.read("policy.json")
    assert x.decide([], policy) == (False, 0, 0, 0)
    assert not x.decide(rows[:-1], policy)[0]
    assert x.decide([*rows, {"error": "timeout"}], policy) == (False, 7, 0, 1)


def test_reference_data_stays_local():
    class Mock:
        def chat(self, text, **settings):
            assert '"reference"' not in text
            return '{"G6":"NONE","G7":"A1"}'

    result = x.run(Mock())
    assert result["Decision"] == "HOLD"
    assert result["Exact selections"] == "2/7"
    assert result["API errors"] == 0


def test_frozen_baseline_misses_both_development_probes():
    cases = x.read("development.json")
    choices = x.offline(cases, x.read("versions.json")["A"])
    assert (choices["G6"], choices["G7"]) == ("A1", "A2")


def test_completed_starter_uses_same_measurement(monkeypatch):
    student = load_lab("09", "starter")
    monkeypatch.setattr(student, "decide", x.decide)
    for changed in (False, True):
        assert student.run(change=changed) == x.run(change=changed)
