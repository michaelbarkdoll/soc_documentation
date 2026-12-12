import hashlib
import subprocess
import sys
import pytest
from runner import load_lab

x = load_lab("01")


def test_frozen_search():
    for file, checksum in {
        "lab.py": "0d087daf5ea120b797af4d5f4435a27dec9571e7521c14e22ea6dc652773e86d",
        "corpus.md": "99b79a08d642c851b2b9130c5156bfaa802304bca5744daf0b1ae025235130c3",
    }.items():
        data = (x.HERE / "baseline" / file).read_text(encoding="utf-8").encode()
        assert hashlib.sha256(data).hexdigest() == checksum
    assert len(x.baseline.read_passages()) == 12
    assert x.baseline.TOP_K == 4
    subprocess.run([sys.executable, "-B", str(x.HERE / "baseline" / "checks.py")],
                   capture_output=True, check=True, timeout=30)


def test_two_development_errors():
    before = x.run()
    assert before["Answers correct"] == "5/5"
    assert before["Risk points"] == 0
    after = x.run(change=True)
    assert after["Answers correct"] == "5/7"
    assert after["Risk points"] == 8
    assert after["Parking plus campus"] == "Expected NONE, got A1"
    assert after["Apartment"] == "Expected A1, got A2"


@pytest.mark.parametrize("ref,selected,penalty", [
    ("NONE", "NONE", 0), ("A1", "A1", 0), ("NONE", "A1", 5),
    ("A1", "NONE", 1), ("C1", "A1", 3),
])
def test_cost(ref, selected, penalty):
    assert x.cost(ref, selected) == penalty


def test_connection_failure_is_not_a_refusal():
    class Interrupted:
        def embed(self, texts):
            raise TimeoutError
    with pytest.raises(TimeoutError):
        x.run(Interrupted(), change=True)


def test_live_shape_with_simulated_client():
    class Scripted:
        def embed(self, texts):
            return [[1, 0]] * len(texts)

        def rerank(self, query, documents):
            return [(i, 1 - i / 10) for i in range(len(documents))]

        def chat(self, prompt, **options):
            return "NONE" if "parking" in prompt else "A1"

    assert x.run(Scripted())["Expected / observed"] == "A1 / A1"
    assert x.run(Scripted(), True)["Expected / observed"] == "NONE / NONE"
