# Lab 09 solution · Reconcile a weekly report

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved workflow](solved.json) · [Checks](tests/check.py)

Start with your own prediction. Open `solved.json` in a separate blank workflow if you want to compare the settings. Keep live and fault off to reproduce the normal offline example. Start desk.py for the CSV.

## Set the clock without activating a job

One interval of Weeks with Monday selected, hour 9 and minute 0 means one Monday run at 09:00 local time. The workflow timezone is America/Chicago. Keep the workflow unpublished. At the bottom of the canvas open the **Select trigger node** chevron next to **Execute**. Change **From Monday at nine** to **From Run once**, then select **Execute**. The exported file covers a single sample week, so a recurring production workflow would need a new export for each date range.

## Trace the missing record

| ID | Room | Category | Starter includes it? |
| --- | --- | --- | --- |
| T101 | Cedar | printing | Yes |
| T102 | Oak | network | Yes |
| T103 | Cedar | printing | Yes |
| T104 | Maple | other | No |

T101 and T103 share a room. Their IDs differ and both count. The starter ignores T104 because `countOther` is false. Set it to true. The expected counts are two printing, one network and one other. Their sum of four matches four rows and four distinct IDs. An acceptable summary is “Printing accounted for two of the four requests, with one network request and one other request.”

## Detect two different errors

With fault on the report adds an unsupported third printing request. The proposed total becomes five. The CSV still has four rows. Report status must be hold.

For the challenge, try counts of three printing, zero network and one other on paper. The sum is four. A test that checks only the sum would pass. Checking each category against the CSV exposes printing and network. The model could also invent a cause while describing correct totals. Keep the wording subject to review.

## Compare with your work

Why does matching the grand total fail to prove the category counts are right? Record one observation that rules out an alternative explanation. Use the [walkthrough](walkthrough.md) to repeat the error exercise. Keep live model wording and offline examples labeled separately.
