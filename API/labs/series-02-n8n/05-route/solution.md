# Series 2 · Lab 05 solution · Route uncertain requests with D3-Nano

[Walkthrough](walkthrough.md) · [Student guide](README.md) · [Solved workflow](solved.json) · [Series directory](../README.md)

## 1. Trace the evidence

T102 reaches network at 0.8. T104 receives the same topic guess but falls below the cutoff. Its extra output requests human review.

| Case | Decisive input | What I observed |
| --- | --- | --- |
| Starter T102 | 0.96 compared with 1 | review |
| Repair T102 | 0.96 compared with 0.8 | network |
| Fault T104 | 0.18 compared with 0.8 | review |
| Boundary T102 | 0.96 compared with 0.96 and then 0.97 | network, then review |

## 2. Repair the starter

Open **Settings → Parameters → Fields to Set → threshold**. Keep **Number** selected. Replace `1` with `0.8`. Keep `live` and `fault` off. Return to the canvas and rerun.

The topic can stay fixed while the route changes. At threshold 0.8, the clarity score for T102 is high enough and the label is network. T104 has the same label but lacks a concrete problem. The lower score correctly sends it to review. Reversing the answer order changes neither lookup because the two names stay the same.

### Route ticket in the corrected workflow

Use Expression mode for each value enclosed by double braces. If you type the expression in the editor, omit the leading equals sign that appears in a saved workflow file. Read the field name or output label above each expression.

```text
network
{{ $json.topic === "network" && $json.clarity >= $('Settings').first().json.threshold && $json.clarity <= 1 && $json.clarity >= 0 }}

printing
{{ $json.topic === "printing" && $json.clarity >= $('Settings').first().json.threshold && $json.clarity <= 1 && $json.clarity >= 0 }}
```


## 3. Check the failure

In the repaired workflow, open **Settings → Parameters → Fields to Set**. Keep `live` false, set `fault` to true and select **Execute** on the canvas.

A topic answer has a choice. A clarity answer has a probability. **Read answers** looks them up by name and type, then keeps the choice and score. Each Switch rule tests the label and an inclusive threshold with a valid score range. An unknown label, unsupported topic or a low score reaches the extra output. A missing probability becomes −1, outside the allowed range.

Inspect **Result**. T104 has the same topic guess as T102 and clarity 0.18. The Switch falls back to `review`. Explain why preserving that branch matters even if a label looks familiar. Turn `fault` off.

## 4. Compare a live result

In a Windows test using the SIU gateway on December 12, 2026, we observed the following behavior. Your result may differ.

D3-Nano proposed network with a clarity estimate of about 0.898. That clears 0.8. Increasing the threshold to 0.9 would have changed this particular decision to review. Compare scores before rounding them for display.

## 5. Explain the decision

A 0.96 score meets an inclusive cutoff of 0.96 exactly. Raising the cutoff to 0.97 holds the same record. These two test cases demonstrate a rule, without measuring its accuracy. Before adopting a threshold, compare wrong automatic routes and missed opportunities across many reviewed fictional requests, including vague and mixed issues.

To check your work, choose **Create workflow** in **Overview**. Beside the new workflow name, choose **More actions (…) → Import → From file** and select [solved.json](solved.json). Set `live` off and run once with `fault` off, then once with `fault` on. Compare the first differing field with your version using the [exact settings](README.md#node-settings). Leave both switches off after the comparison.
