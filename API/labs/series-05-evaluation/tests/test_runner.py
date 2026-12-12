import pytest

from gateway import Gateway, GatewayError
from runner import load_lab, render, main


def test_choices():
    with pytest.raises(ValueError):
        load_lab("00")
    with pytest.raises(ValueError):
        load_lab("01", "../solved")


def test_no_key(monkeypatch):
    monkeypatch.delenv("SIU_AI_KEY", raising=False)
    monkeypatch.setattr("sys.stdin.isatty", lambda: False)
    assert main(["01", "--live"]) == 3


def test_report_escapes_values():
    text = render({"mode": "offline", "scenario": "change", "source": "solved",
                   "lab": "04", "metrics": {"<metric>": "<script>"}, "calls": []})
    assert "&lt;metric&gt;" in text and "<script>" not in text
    assert "Changed input" in text


def test_unsupported_level_stops_before_transport():
    with pytest.raises(ValueError):
        Gateway("dummy").chat("example", effort="medium")


def test_ci_gate_controls():
    assert main(["--gate"]) == 0
    assert main(["--gate", "--inject"]) == 1
