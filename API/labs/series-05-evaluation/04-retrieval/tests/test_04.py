import json

import pytest

from gateway import GatewayError
from runner import load_lab

x = load_lab("04")


def test_rank_missing_and_first_position():
    assert x.reciprocal_rank(["B1", "A1"], "A1") == 0.5
    assert x.reciprocal_rank(["B1", "A1"], "B1") == 1
    assert x.reciprocal_rank(["B1", "A1"], "E1") == 0


def test_same_questions_at_all_cutoffs():
    rows = json.loads(x.DATA.read_text(encoding="utf-8"))
    for k, before, after in [(1, "1/4", "2/4"), (2, "2/4", "3/4"), (4, "3/4", "3/4")]:
        report = x.metrics(rows, k)
        assert report["Before"] == {"hits": before, "mrr": 0.4375}
        assert report["After"] == {"hits": after, "mrr": 0.625}
    assert x.run()["Unknowns excluded"] == 1
    assert x.run(change=True)["After recall@2"] == "3/4"


@pytest.mark.parametrize("indices", [[0], [1, 1], [0, True], [0, 2], [-1, 0]])
def test_bad_reranking(indices):
    with pytest.raises(ValueError):
        x.reorder(["A1", "B2"], indices)


def test_exclusions_and_cutoffs():
    rows = json.loads(x.DATA.read_text(encoding="utf-8"))
    with pytest.raises(ValueError, match="answerable"):
        x.metrics(rows[-1:], 1)
    for k in (0, 5, 1.5, True):
        with pytest.raises(ValueError, match="Choose k"):
            x.metrics(rows, k)


class Client:
    def embed(self, texts):
        assert len(texts) == 13
        return [[1, 0], [1, 1], [1, 0]] + [[0, 1]] * 10

    def rerank(self, query, docs):
        assert "apartment" in query and len(docs) == 4
        return [(1, .85), (0, .55), (2, .09), (3, .03)]


def test_compare_only_the_live_pair():
    result = x.run(Client())
    assert result["Before recall@1"] == "0/1"
    assert result["After recall@1"] == "1/1"
    assert result["MRR at four before / after"] == "0.5000 / 1.0000"


def test_partial_ranking_disallows_score():
    fake = Client()
    fake.rerank = lambda q, docs: [(1, .85)]
    with pytest.raises(GatewayError, match="omitted"):
        x.run(fake)
