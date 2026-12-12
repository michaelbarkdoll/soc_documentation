import json

import pytest
from runner import load_lab

x = load_lab("05")


def test_each_failure_has_a_reason():
    passages = {p["ID"]: p["Text"] for p in load_lab("01").baseline.read_passages()}
    rows = json.loads(x.DATA.read_text(encoding="utf-8"))
    scores = {row["id"]: x.inspect(row, passages) for row in rows}
    assert scores["G1"]["correct"]
    assert scores["G2"]["valid"] and not scores["G2"]["backed"]
    assert not scores["G3"]["valid"]
    assert scores["G4"]["unknown"] and scores["G4"]["correct"]
    assert scores["G5"]["backed"] and not scores["G5"]["correct"]
    assert not scores["G6"]["answered"] and not scores["G6"]["correct"]


def test_one_repair_does_not_fix_refusals():
    initial = x.run()
    fixed = x.run(change=True)
    assert initial["Correct overall"] == "2/6"
    assert fixed["Correct overall"] == "3/6"
    assert initial["Supported quotes"] == "2/4"
    assert fixed["Supported quotes"] == "3/4"
    for result in (initial, fixed):
        assert result["Valid citations"] == "3/4"
        assert result["Correct refusals"] == "1/2"
        assert result["Unnecessary refusals"] == 1


@pytest.mark.parametrize("quote,ok", [
    ("One sentence.", True), ("One sentence", False), ("One number.", False),
    ("One sentence. Two more.", False), ("Two more.", False),
])
def test_exact_first_sentence(quote, ok):
    assert x.supported(quote, "One sentence. Two more.") is ok


class Reply:
    def __init__(self, text):
        self.text = text

    def chat(self, prompt, **kwargs):
        return self.text


def test_single_live_answer_has_no_refusal_denominator():
    answer = "The Qwen4 context window holds 131,072 tokens across the prompt, history and answer. [C2]"
    result = x.run(Reply(answer))
    assert result["Correct overall"] == "1/1"
    assert result["Correct refusals"] == "No eligible rows"


def test_only_none_is_a_refusal():
    result = x.run(Reply("NONE"), change=True)
    assert result["Correct refusals"] == "1/1"
    assert result["Valid citations"] == "No eligible rows"
    assert x.run(Reply("NONE [A1]"), change=True)["Correct refusals"] == "0/1"
