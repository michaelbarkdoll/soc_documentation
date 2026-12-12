# Series 2 · Lab 04 solution · Validate JSON before accepting a draft

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Solved workflow](solved.json) · [Series directory](../README.md)

## 1. Trace the evidence

The sample parses and passes when the condition checks summary. A missing summary fails the field check. A broken object never reaches that check.

| Case | Decisive input | What I observed |
| --- | --- | --- |
| Starter | Object contains summary but the test reads subject | invalid_fields |
| Repair | All four tests pass | accepted, T102, normal |
| Fault | The content ends before a value and closing brace | invalid_json |
| Missing field | Valid object lacks summary | invalid_fields |

## 2. Repair the starter

In **Required fields?**, edit the left expression of condition 2. Change both occurrences of `record.subject` to `record.summary`. Keep the Boolean comparison **is true**, leave all four conditions joined by **AND** and return to the canvas.

Parsing answers whether the workflow can read an object. It cannot establish that a field exists. The broken fixture fails before the field tests. The missing-field example reaches them but fails the check for a nonblank string. Both preserve T102 from local Settings so a reviewer can find the original request.

### Required fields? in the corrected workflow

Use Expression mode for each value enclosed by double braces. If you type the expression in the editor, omit the leading equals sign that appears in a saved workflow file. Read the field name or output label above each expression.

```text
1. {{ $json.record.ticket_id === $('Settings').first().json.ticket_id }}
2. {{ typeof $json.record.summary === "string" && $json.record.summary.trim().length > 0 }}
3. {{ ["normal","urgent"].includes($json.record.priority) }}
4. {{ $json.finish === "stop" }}
```


## 3. Check the failure

In the repaired workflow, open **Settings → Parameters → Fields to Set**. Keep `live` false, set `fault` to true and select **Execute** on the canvas.

The parser applies `JSON.parse` to the content string. **Object present?** excludes a null value, an array or a non-object. **Required fields?** tests the precise ticket ID, a nonblank string, an allowed priority and a completed reply. The four checks must all succeed. The stamp `accepted` describes this limited contract only.

Compare `invalid_json` in **Result** with `invalid_fields` from the starter. Neither branch emits a usable summary. Restore `fault` to false.

## 4. Compare a live result

In a Windows test using the SIU gateway on December 12, 2026, we observed the following behavior. Your result may differ.

The model returned T102, normal priority and a brief statement that the VPN would not connect. It passed both gates. I would keep “normal” as a proposed classification, because the requester did not specify urgency.

## 5. Explain the decision

“VPN access restored.” could be valid text under the rules. The sender only said the VPN would not connect. A human must reject the invented resolution. The validation rules screen structure and completion, while the source text provides the evidence for meaning.

To check your work, choose **Create workflow** in **Overview**. Beside the new workflow name, choose **More actions (…) → Import → From file** and select [solved.json](solved.json). Set `live` off and run once with `fault` off, then once with `fault` on. Compare the first differing field with your version using the [exact settings](README.md#node-settings). Leave both switches off after the comparison.
