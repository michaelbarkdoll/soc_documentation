# Series 2 · Lab 02. Map a Qwen4 reply to a ticket

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

**[Start the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**45 minutes** · Complete Lab 01 or start n8n locally and understand an item, a field and a branch.

A technician receives a summary containing one word, “assistant”. The gateway returned a useful sentence, but the workflow picked the wrong field. You will fix the mapping and show why a second, partly written sentence belongs on hold.

## What you will learn

- Trace an HTTP Request through a fictional ticket.
- Map a nested reply into named fields.
- Hold an unfinished reply for review.

## Before you run

A **chat response** groups generated text and information about how it was produced. **JSON** represents values in named fields, lists and objects. A **mapping** chooses a source field and gives it a place in the output. A **token** is a unit of text counted by the model. An **expression** reads or calculates a value at run time.

Use Node.js 24.15.0 and n8n 2.50.9 from the [local setup guide](../SETUP.md). Start with [starter.json](starter.json). Both workflows are inactive. Run with **Execute**. Keep `live` off for the first two exercises. The offline cases use embedded copies of the fixtures so you can inspect every field. The offline cases need no network service outside n8n.

## Compare three cases

| Run | Action | What to check |
| --- | --- | --- |
| Offline | Repair the starter with live and fault off. | T101 has a printer summary, finish stop, status complete and 71 total tokens in the sample. |
| Offline fault | Turn only fault on. | The sample ends at “The printer pauses”. Its finish is length, status is hold and tokens is 66. |
| Live SIU | On campus or VPN, attach SIU_AI_KEY to the SIU nodes. Turn only live on. | Check T101, the returned model, a complete sentence and the actual token count. The wording and count can vary. |

## Node settings

Use [solved.json](solved.json) for the full importable diagram, expressions and connections. The tables and editor values below show what to inspect after import. Keep node names unchanged because expressions can refer to them by name.

| Node name | Type | Configuration |
| --- | --- | --- |
| Start | Manual Trigger | Run from Execute. |
| Settings | Edit Fields | Boolean live and fault false. ticket_id = T101. request = Printer pauses midway. |
| Live run? | If | True → Ask Qwen4. False → Sample reply. |
| Sample reply | Edit Fields | JSON Output. fault selects the short reply. |
| Map reply | Edit Fields | Manual Mapping. Five fields from the paths below. Keep Include Other Input Fields off. |
| Check completion | Edit Fields | Append a status to the mapped values. Only a stop with nonempty summary gets complete. |
| Result | No Operation | Keep the last item unchanged for inspection. |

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


### Ask Qwen4

Set **HTTP Request → Method → POST** and **URL** to `https://api.cs.siu.edu/v1/chat/completions`. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth** with the private `SIU_AI_KEY` credential described in the [live steps](walkthrough.md). Set **Send Body** on, **Body Content Type → JSON**, **Specify Body → Using JSON**, **Follow Redirects** off and **Timeout** to 120000 milliseconds. Leave retries off.

The request uses one user message, `reasoning_effort` of `low` and `max_tokens` of 1024. Qwen4 also accepts `high` and `xhigh`. Use `low` here to keep the exercise short. The JSON box uses **Expression** mode.

```text
{{ ({model:"Qwen4-35B-A3B-128K",
  messages:[{role:"user",content:
    "Restate this fictional help desk request in one short sentence. Do not add a diagnosis. Request: " + $json.request}],
  reasoning_effort:"low",max_tokens:1024}) }}
```

## Check the supplied example

Run one command from `API/labs/series-02-n8n` after the pinned install. The runner imports the supplied solved workflow into a temporary profile. It checks the normal and fault cases with [these assertions](tests/check.py). It cannot see edits you made in your browser. Compare your own **Result** separately.

Windows PowerShell

```powershell
py -3 verify.py --lab 02
```

WSL Ubuntu, Linux or macOS

```bash
python3 verify.py --lab 02
```

Look for `PASS 02 offline` and `PASS 02 fault`. If an assertion fails, check the first differing node in your workflow against [the solution](solution.md).

## Challenge

In an offline copy, open **Map reply → Add Field**. Add a String called `speaker` in Expression mode with `{{ $json.choices[0].message.role }}`. Execute again. Compare `speaker` and `summary` in that node. Then explain why the new field disappears from **Result** when the next node maps only its own fields.

## Submission

- A map from each nested source to the result field.
- The normal and shortened replies with their finish values.
- One comparison between the summary and the original issue.

Use a short table or annotated screenshots of the result. Give each image a caption and describe the evidence in text. Explain your change and answer this question in your own words. **How could a complete message still mislead a technician?** Do not submit credentials or exported private profiles.

## Rubric

| Evidence | Points |
| --- | --- |
| Identify the first choice and message. | 25 |
| Repair the mapping and keep the ticket ID. | 25 |
| Explain why the partial output is held. | 25 |
| Compare a reply to the original evidence. | 25 |
| Total | 100 |

## Cleanup

Turn both switches off. Leave the workflow unpublished. Close the browser after recording a sanitized result and stop n8n with Ctrl+C in the terminal. Follow [setup and cleanup](../SETUP.md) for a shared computer.

## Reference

[SIU model guide for Qwen4-35B-A3B-128K](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [n8n import instructions](https://docs.n8n.io/workflows/export-import/) · [HTTP credentials](https://docs.n8n.io/integrations/builtin/credentials/httprequest/) · [Edit Fields](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.set/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/)
