# Series 2 · Lab 02 solution · Map a Qwen4 reply to a ticket

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Solved workflow](solved.json) · [Series directory](../README.md)

## 1. Trace the evidence

The first entry is choices[0]. Its message.content describes T101. A length finish holds the partial text even though that text exists.

| Case | Decisive input | What I observed |
| --- | --- | --- |
| Starter | message.role → summary | assistant, complete |
| Repair | message.content → summary | The printer pauses partway through a job. |
| Fault | finish_reason = length | The printer pauses, hold, 66 tokens |
| Challenge | role and summary supplied separately | assistant and the full sentence appear together |

## 2. Repair the starter

Open **Map reply → Parameters → Fields to Set → summary**. Use **Expression** mode. In the existing expression replace only `message.role` with `message.content`. The complete editor value is `{{ $json.choices[0].message.content.trim() }}`. Keep its type **String**.

In the complete fixture, the first choice holds a message with two useful pieces of data. The role identifies the speaker. The content describes the reported problem. Both are nonempty, which explains how the starter could say complete even as the summary was wrong. The repaired mapping reads the content and keeps the speaker separate.

### Map reply in the corrected workflow

Use Expression mode for each value enclosed by double braces. If you type the expression in the editor, omit the leading equals sign that appears in a saved workflow file. Read the field name or output label above each expression.

```text
ticket_id (string)
{{ $('Settings').first().json.ticket_id }}

model (string)
{{ $json.model }}

summary (string)
{{ $json.choices[0].message.content.trim() }}

finish (string)
{{ $json.choices[0].finish_reason }}

tokens (number)
{{ $json.usage.total_tokens }}
```


## 3. Check the failure

In the repaired workflow, open **Settings → Parameters → Fields to Set**. Keep `live` false, set `fault` to true and select **Execute** on the canvas.

The current input is `$json`. Brackets select the first list entry. The dot then moves into `message` and finally `content`. Calling `trim()` removes whitespace at the ends. The separate field `finish_reason` reports why generation ended. A stop signal alone cannot tell you whether the mapped text is accurate.

Open **Result**. Expect “The printer pauses”, 66 tokens, `length` and `hold`. The output keeps the fragment so a reviewer can inspect it. Turn `fault` off.

## 4. Compare a live result

In a Windows test using the SIU gateway on December 12, 2026, we observed the following behavior. Your result may differ.

The live reply used 114 total tokens and finished with `stop`. It said the printer stopped in the middle of a job and needed checking. “Stopped” is stronger than “pauses”. A careful handoff would retain the sender’s exact description.

## 5. Explain the decision

An example of an unsupported summary is “The printer has a jam.” It is grammatical and could finish normally. The request mentions a pause and gives no cause. A technician should compare the wording against the request before relying on it.

To check your work, choose **Create workflow** in **Overview**. Beside the new workflow name, choose **More actions (…) → Import → From file** and select [solved.json](solved.json). Set `live` off and run once with `fault` off, then once with `fault` on. Compare the first differing field with your version using the [exact settings](README.md#node-settings). Leave both switches off after the comparison.
