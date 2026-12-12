# Lab 07 solution · Build an FAQ sub-workflow

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved workflow](solved.json) · [Checks](tests/check.py)

Start with your own prediction. Open `solved.json` in a separate blank workflow if you want to compare the settings. Keep live and fault off to reproduce the normal offline example.

## Work the ranking by hand

In **Settings**, change `limit` from 1 to 2. Keep both switches off. In [the fixture](data/faq.json) the result rows arrive in order 2, 0, 3, 1. Sort by the supplied index before pairing a vector with a passage. The query is [1, 0]. For this query the cosine score is the first coordinate of a candidate divided by its length.

| Input index | Record | Vector | Cosine |
| ---: | --- | --- | ---: |
| 0 | Query | [1, 0] | 1 |
| 1 | F1 | [1, 0] | 1 |
| 2 | F2 | [4, 3] | 0.8 |
| 3 | F3 | [0, 1] | 0 |

The length of [4, 3] is 5, so its score is 4 divided by 5. The supplied child drops the query from the candidate list. A limit of 1 retains only F1. A limit of 2 passes F1 and F2 to the reranker.

## Resolve the citation

The practice reranker chooses shortlist index 1. Follow that index to F2, then copy its text from the trusted card. The correct offline output is “To reach the gateway from home, connect to the SIU VPN first.” The first-stage input index for F2 was 2. Its second-stage position is 1.

With fault on, index 9 is out of bounds. Result must report hold and return no passage or citation. Even a valid index still requires a person to inspect whether the text answers the question.

## Check the challenge

Reverse the two candidates before ranking. F2 is now at position 0. Hard-coding index 1 would attach a printer passage. Save the exact submitted shortlist with the ranking result. On a live run use the observed order and compare the selected ID with F2. Cosine and reranker scores have different meanings and should not be subtracted.

## Compare with your work

What evidence would distinguish a retrieval mistake from a ranking mistake? Record one observation that rules out an alternative explanation. Use the [walkthrough](walkthrough.md) to repeat the error exercise. Keep live model wording and offline examples labeled separately.
