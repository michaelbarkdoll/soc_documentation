# Series 2 · Lab 03 solution · Summarize four CSV tickets

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Solved workflow](solved.json) · [Series directory](../README.md)

## 1. Trace the evidence

Four rows become one list. T101 and T103 both mention printing. The fault blanks T103, so the workflow stops even though four rows remain.

| Case | Decisive input | What I observed |
| --- | --- | --- |
| Starter | Normalize T101 | room Cedar, request Cedar |
| Repair | Normalize T101 | room Cedar, request Printer pauses midway |
| Aggregate | Four rows enter Collect tickets | One output item with four entries |
| Fault | Blank T103 after extraction | 4 rows, incomplete, empty summary |

## 2. Repair the starter

Open **Normalize → Parameters → Fields to Set → request**. Leave the type **String** and keep **Expression** selected. Replace `$json.room` with `$json.request` in this field only. Keep the condition about T103 and `trim()`. Run the workflow again.

I counted two Cedar printing reports, T101 and T103. T102 is the Oak VPN issue and T104 asks for help in Maple without naming a problem. Those four source rows account for the whole file. The sample handoff happens to agree even in the starter. Looking at `first_request` reveals that the starter passed a room where a problem description belonged.

### Normalize in the corrected workflow

Use Expression mode for each value enclosed by double braces. If you type the expression in the editor, omit the leading equals sign that appears in a saved workflow file. Read the field name or output label above each expression.

```text
ticket_id (string)
{{ String($json.ticket_id || "").trim().toUpperCase() }}

room (string)
{{ String($json.room || "").trim() }}

category (string)
{{ String($json.category || "").trim().toLowerCase() }}

request (string)
{{ $('Settings').first().json.fault && $json.ticket_id === "T103" ? "" : String($json.request || "").trim() }}
```


## 3. Check the failure

In the repaired workflow, open **Settings → Parameters → Fields to Set**. Keep `live` false, set `fault` to true and select **Execute** on the canvas.

The first expression trims whitespace and converts the ID to uppercase. A second trims rooms. Categories are trimmed and lowercased. The last expression chooses between an empty test string for T103 and the original request with outer whitespace removed. **Four complete?** checks for exactly four items and all four nonempty fields on each item. It does not check for duplicate IDs.

In **Result**, verify `rows` is 4, `status` is `incomplete`, `missing_requests` contains T103 and `summary` is empty. Check that **Hold batch** ran. Turn `fault` off.

## 4. Compare a live result

In a Windows test using the SIU gateway on December 12, 2026, we observed the following behavior. Your result may differ.

The model mentioned all four IDs and grouped the two Cedar reports as one shared printing issue. The CSV establishes two printing requests in Cedar. It does not establish that the same printer or cause was involved. I would keep the count of two and ask the technician to check the relationship.

## 5. Explain the decision

The fault leaves the row present. A count of four would therefore pass. Checking the request too catches the damage and keeps the entire group out of chat. A further safeguard would confirm that all four ticket IDs are distinct. Two printing rows can describe different events even if their text is similar.

To check your work, choose **Create workflow** in **Overview**. Beside the new workflow name, choose **More actions (…) → Import → From file** and select [solved.json](solved.json). Set `live` off and run once with `fault` off, then once with `fault` on. Compare the first differing field with your version using the [exact settings](README.md#node-settings). Leave both switches off after the comparison.
