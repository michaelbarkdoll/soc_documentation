# Lab 10 solution · Replay intake without duplicates

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

[Student guide](README.md) · [Walkthrough](walkthrough.md) · [Solved workflow](solved.json) · [Checks](tests/check.py)

Start with your own prediction. Open `solved.json` in a separate blank workflow if you want to compare the settings. Keep live and fault off to reproduce the normal offline example. Start desk.py and use a fresh ledger for this lab before reproducing these values.

## Start clean

Open a new profile and check that the Lab 10 state shows zero drafts. Choose **Create workflow** in **Overview**. Beside the workflow name, select **More actions (…) → Import → From file** and choose `10-replay/starter.json`. The starter uses room. Cedar occurs twice, so the key count is three. Both records need separate review histories. The blocked path stops before the desk is called for writes.

## Show the two passes

Use `Settings → keyField → ticket_id`. Keep both switches off. Execute twice without resetting the local desk. A ticket stored in Lab 08 does not count as a Lab 10 record because the key includes the lab number.

| Evidence | Before intake | Pass one | Pass two |
| --- | ---: | ---: | ---: |
| Newly created drafts | 0 | 4 | 0 |
| Stored draft IDs | 0 | 4 | 4 |
| Local outbox IDs | 0 | 3 | 3 |
| Rejected IDs | 0 | 1 | 1 |
| Rejected IDs in the outbox | 0 | 0 | 0 |

The expected outbox contains exactly T101, T102 and T103. T104 is rejected. The ledger stores one row per lab and ticket. A repeated key returns the stored decision without inserting another draft. Every second-pass receipt has created false. **Audit IDs** checks the stored text, citation and decision against the original review records. Their mismatch count is zero.

## Prove the guard works

With fault on, Pair reviews cannot find a recorded decision for T104. The false branch stops all four proposed writes. The four earlier stored rows survive. Turn fault off and ask Qwen4 to suggest one manual check. An acceptable suggestion is “Compare every outbox ID against the rejection list.”

An early SIU run on December 12, 2026 produced a plausible but incorrect summary. Qwen4 inferred three new drafts from three approved IDs. The ledger recorded **four** new drafts because a rejection is also stored. The current workflow sends the number created explicitly and keeps Qwen4’s review suggestion separate. Result writes the numeric audit directly from the ledger. On the first pass, read “4 new drafts. 3 approved locally. 1 rejected.” On replay the first number becomes zero.

For the challenge, replace T103 with T104 in a hypothetical three-ID outbox. The count still appears correct. An exact ID comparison fails and the intersection of the rejected and outbox lists contains T104. Both checks expose the mistake. A count-only dashboard would hide it.

## Compare with your work

Why does checking both the exact IDs and the counts give a stronger proof than counting drafts alone? Record one observation that rules out an alternative explanation. Use the [walkthrough](walkthrough.md) to repeat the error exercise. Keep live model wording and offline examples labeled separately.
