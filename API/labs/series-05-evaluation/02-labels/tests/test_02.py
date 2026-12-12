import json

import pytest
from runner import load_lab

x = load_lab("02")


def test_split_and_adjudication():
    original = x.run()
    assert original["Initial agreement"] == "8/10"
    assert original["Review IDs"] == "D2, D4"
    assert original["Unknown labels"] == 4
    assert original["Shared families"] == "None"
    assert original["Development / held"] == "6 / 4"
    changed = x.run(change=True)
    assert changed["Shared families"] == "remote"
    assert changed["Development / held"] == "5 / 5"
    assert changed["Split status"] == "Block"
    assert x.run() == original  # Exercise changes stay in memory.


def test_new_questions_same_family():
    first = [{"family": "topic", "question": "A"}]
    second = [{"family": "topic", "question": "B"}]
    assert x.shared_families(first, second) == {"topic"}
    assert not x.shared_families(first, [])


def test_missing_label_is_rejected(tmp_path, monkeypatch):
    rows, labels = x.read(False)
    del labels["D4"]
    (tmp_path / "questions.json").write_text(json.dumps(rows), encoding="utf-8")
    (tmp_path / "labels.json").write_text(json.dumps(labels), encoding="utf-8")
    monkeypatch.setattr(x, "DATA", tmp_path)
    with pytest.raises(ValueError, match="unique ID"):
        x.run()


def test_dev_matches_original_scenarios():
    questions, labels = x.read(False)
    source = load_lab("01").HERE / "data" / "development.json"
    for row in json.loads(source.read_text(encoding="utf-8")):
        item = next(q for q in questions if q["question"] == row["question"])
        assert item["split"] == "dev"
        assert labels[item["id"]]["final"] == row["reference"]


@pytest.mark.parametrize("answer,agreement", [("A1", "1/1"), ("A2", "0/1"), ("A1.", "0/1")])
def test_live_label_is_only_advice(answer, agreement):
    class Assistant:
        def chat(self, prompt, **kwargs):
            assert "apartment" in prompt
            assert "shuttle" not in prompt
            assert "H1" not in prompt
            return answer

    info = x.run(Assistant())
    assert info["Frozen label"] == "A1"
    assert info["Model agreement"] == agreement
    assert info["Label changed"] == "No"
