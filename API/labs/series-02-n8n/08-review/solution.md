# Lab 08 solution · Review a cited reply

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved workflow](solved.json) · [Checks](tests/check.py)

Start with your own prediction. Open `solved.json` in a separate blank workflow if you want to compare the settings. Keep live and fault off to reproduce the normal offline example. Start desk.py and use a fresh ledger for this lab before reproducing these values.

## Separate source checking from approval

The fixture sentence asks the student to connect to SIU VPN. **Prepare draft** appends [F2] from **Evidence**. F2 supports the connection requirement. T102 says the student already tried to connect. The source supplies no diagnosis, so I would reject this reply and ask, “What message appears when the connection fails?” I would avoid asking for private account details.

## Compare four observations

Use a fresh Lab 08 ledger before the first and third trials. Set live and fault off. Change the starter decision to approve to reproduce the practice branch.

| Trial | Condition | Drafts | Outbox | Rejected |
| --- | --- | ---: | ---: | ---: |
| 1 | Practice approval | 1 | 1 | 0 |
| 2 | Same ledger, same ID, second approval | 1 | 1 | 0 |
| 3 | Fresh ledger, askReviewer true, before submitting | 0 | 0 | 0 |
| 4 | Submit reject in the waiting form from trial 3 | 1 | 0 | 1 |

The first trial is a controlled demonstration. Only the fourth trial records a person’s decision at the form. The repeated approval returns created false. Replacing that repeat with reject would report conflict because the first decision already exists. A second run cannot silently revise history.

## Demonstrate safe failure

Clear Lab 08 only and restart the desk. With askReviewer off and fault on, Practice decision sends reject despite the approval fixture. The item remains visible under items but outbox_ids is empty. In a live run the no-review branch is equally conservative. A human must inspect any generated wording before it can enter the local outbox.

## Compare with your work

What is the difference between an accurate quotation and a useful answer? Record one observation that rules out an alternative explanation. Use the [walkthrough](walkthrough.md) to repeat the error exercise. Keep live model wording and offline examples labeled separately.
