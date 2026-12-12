# Lab 06 solution · Retry a rate-limited batch

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved workflow](solved.json) · [Checks](tests/check.py)

Start with your own prediction. Open `solved.json` in a separate blank workflow if you want to compare the settings. Keep live and fault off to reproduce the normal offline example.

## Follow the same ticket through both attempts

Set `Settings → retryLimit` to the number `1` and execute with live and fault off. Four input rows include two copies of T101. Compare the room and request text before dropping the repeat.

| Ticket | First status | Second status | Final receipt | Accepted? |
| --- | ---: | ---: | --- | --- |
| T101 | 200 | No retry | T101/1 | Yes |
| T102 | 429 | 200 | T102/2 | Yes |
| T103 | 200 | No retry | T103/1 | Yes |

T101 and T103 each consumed one attempt. T102 used two but owns only one receipt. The sum is four. **Keep first ID** stops a duplicate from entering the loop. **Return receipt** ensures the retry replaces the old status before anything reaches the done output.

## Prove the bound

With fault on, T102 gets a second 429. Look at the outgoing connection from **Second attempt**. It goes to **Return receipt**, never back to **Retry once?**. Processing the next ID still works. Accepted now contains T101 and T103, held contains T102, and the attempt sum stays four.

A suitable handoff is “T101 and T103 were accepted. Hold T102 for a later review after the second rate limit.” A claim that the printer was repaired would go beyond the receipts.

## Check the challenge

Moving an identical copy of T101 cannot change these counts. Put different messages under T101 and the kept text now depends on order. Compare both versions and send conflicting messages to a person before counting. This first-occurrence rule covers one run only. Lab 10 adds a stored key for repeated runs.

## Compare with your work

Why would a delayed response make a real retry unsafe if the first request already succeeded? Record one observation that rules out an alternative explanation. Use the [walkthrough](walkthrough.md) to repeat the error exercise. Keep live model wording and offline examples labeled separately.
