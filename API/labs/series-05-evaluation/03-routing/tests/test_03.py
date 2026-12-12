import pytest

from gateway import GatewayError
from runner import load_lab

x = load_lab("03")


@pytest.mark.parametrize("text,reference,expected", [
    ('{"status":429}', 429, (True, True, True)),
    ('{"status":400}', 429, (True, True, False)),
    ('{"status":"429"}', 429, (True, False, False)),
    ('{"status":429.0}', 429, (True, False, False)),
    ('{"status":true}', 429, (True, False, False)),
    ('{"status":null}', None, (True, True, True)),
    ('{"status":429}', None, (True, True, False)),
    ('{"status":null}', 429, (True, True, False)),
    ('{"status":429,"status":400}', 400, (True, False, False)),
    ('{"status":900}', 429, (True, False, False)),
    ('{"status":NaN}', None, (False, False, False)),
    ('{"status":400,}', 400, (False, False, False)),
    ('[]', 400, (True, False, False)),
])
def test_grade(text, reference, expected):
    assert x.grade(text, reference) == expected


def test_counts_do_not_conflate_missing_and_wrong():
    report = x.run()
    assert report["Valid JSON"] == "5/6"
    assert report["Status contract"] == "4/6"
    assert report["All claims incl. null"] == "3/6"
    assert report["Correct codes"] == "1/4"
    assert report["Correct routes"] == "6/7"
    assert report["Chat API failures"] == 1
    changed = x.run(change=True)
    assert changed["Correct codes"] == "2/4"
    assert changed["Correct routes"] == "6/7"
    assert changed["Status contract"] == "4/6"


class Scripted:
    def decide(self, payload):
        assert "rate limit" in payload["input"]
        assert payload["questions"][0]["name"] == "topic"
        return {"answers": [{"name": "ignored"},
                            {"name": "topic", "type": "choice", "choice": "limits"}]}

    def chat(self, prompt, **kwargs):
        assert "HTTP 429" in prompt
        return '{"status":429}'


def test_both_legs_of_live_trial():
    report = x.run(Scripted())
    assert report["Correct codes"] == "1/1"
    assert report["Correct routes"] == "1/1"
    assert report["Chat API failures"] == 0


@pytest.mark.parametrize("answers", [None, [], [{"name": "topic", "type": "choice"}],
                                     [{"name": "other", "type": "choice", "choice": "limits"}]])
def test_missing_choice_means_no_score(answers):
    client = Scripted()
    client.decide = lambda payload: {"answers": answers}
    with pytest.raises(GatewayError):
        x.run(client)
