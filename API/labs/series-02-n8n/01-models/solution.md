# Series 2 · Lab 01 solution · Discover SIU models in n8n

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Solved workflow](solved.json) · [Series directory](../README.md)

## 1. Trace the evidence

The exact ID matches one of three sample IDs. Removing that entry leaves two. The second run stops before either question node.

| Case | Decisive input | What I observed |
| --- | --- | --- |
| Starter | Qwen4 compared with three IDs | unavailable, 3 available |
| Repair | Qwen4-35B-A3B-128K compared with the same three IDs | ready, T101, one question |
| Fault | Full ID compared with two different IDs | unavailable, 2 available, empty question |
| Challenge | Full ID followed by one space | unavailable, 3 available |

## 2. Repair the starter

Open **Settings → Parameters → Fields to Set → wanted**. Keep the type **String**. Replace `Qwen4` with `Qwen4-35B-A3B-128K`, with no quotation marks or extra spaces. Leave both switches off.

The starter looks for an entry that equals `Qwen4`. The first entry contains that text, but also includes the size and context suffix. The exact comparison fails. Copying the whole ID resolves the mismatch. A trailing space becomes another character, so the challenge fails with all three entries still available.

### Read model IDs in the corrected workflow

Use Expression mode for each value enclosed by double braces. If you type the expression in the editor, omit the leading equals sign that appears in a saved workflow file. Read the field name or output label above each expression.

```text
ids (array)
{{ $json.data.map(row => row.id) }}
```


## 3. Check the failure

In the repaired workflow, open **Settings → Parameters → Fields to Set**. Keep `live` false, set `fault` to true and select **Execute** on the canvas.

The conditional uses `ids.includes(wanted)`. That compares whole entries with the selected text. It succeeds on an exact name, including capitalization and punctuation. The live request uses the fixed Qwen4 ID, so restore that exact ID before going live. Choosing another catalog entry alone would leave a mismatched request body.

Open **Result**. Expect `unavailable`, `available` equal to 2 and an empty `question`. Explain why the workflow never reaches the sample or live question stage. Turn `fault` off.

## 4. Compare a live result

In a Windows test using the SIU gateway on December 12, 2026, we observed the following behavior. Your result may differ.

The scoped catalog contained eight IDs. Qwen4 asked whether the printer paused on every document or just certain files or applications. That question narrows the symptom without declaring a cause. The number of models can differ across keys.

## 5. Explain the decision

The sample question distinguishes an issue affecting every job from one affecting only long documents. Both possibilities fit the source. “Did a bad driver cause the printer to pause?” presupposes a cause we have no evidence for. Write your own neutral follow-up and compare it with the model question.

To check your work, choose **Create workflow** in **Overview**. Beside the new workflow name, choose **More actions (…) → Import → From file** and select [solved.json](solved.json). Set `live` off and run once with `fault` off, then once with `fault` on. Compare the first differing field with your version using the [exact settings](README.md#node-settings). Leave both switches off after the comparison.
