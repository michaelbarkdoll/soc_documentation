# Series 2 · Lab 04. Validate JSON before accepting a draft

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

**[Start the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**55 minutes** · Lab 02 or equivalent experience opening a chat response and following an If branch.

One reply is readable but has no summary. Another ends after a colon. A reviewer needs different clues for each failure. You will use two gates to keep both replies away from the accepted record.

## What you will learn

- Parse text as a JSON object.
- Check the ID, summary, priority and finish reason.
- Separate syntax errors from field failures.

## Before you run

A **JSON object** groups named fields inside braces. **Parsing** converts a string of text into values a workflow can inspect. **Validation** tests those values against rules. An **If** node chooses between true and false outputs. Here an **accepted** record has the expected structure and still needs a human accuracy check.

Use Node.js 24.15.0 and n8n 2.50.9 from the [local setup guide](../SETUP.md). Start with [starter.json](starter.json). Both workflows are inactive. Run with **Execute**. Keep `live` off for the first two exercises. The offline cases use embedded copies of the fixtures so you can inspect every field. The offline cases need no network service outside n8n.

## Compare three cases

| Run | Action | What to check |
| --- | --- | --- |
| Offline | Repair the starter with live and fault off. | Result reports accepted for T102 with priority normal and the sample summary VPN connection fails. |
| Offline fault | Turn only fault on. | The broken string returns invalid_json. No draft text is accepted and Required fields? is skipped. |
| Live SIU | On campus or VPN, attach SIU_AI_KEY to the SIU nodes. Turn only live on. | Expect T102, a short summary and normal priority. Record a rejection if the model adds formatting or misses a field. |

## Node settings

Use [solved.json](solved.json) for the full importable diagram, expressions and connections. The tables and editor values below show what to inspect after import. Keep node names unchanged because expressions can refer to them by name.

| Node name | Type | Configuration |
| --- | --- | --- |
| Start | Manual Trigger | Run from Execute. |
| Settings | Edit Fields | Boolean live and fault false. ticket_id = T102. request = VPN will not connect. |
| Live run? | If | True → Ask Qwen4. False → Sample reply. |
| Sample reply | Edit Fields | JSON Output. fault selects the truncated content string. |
| Parse JSON | Edit Fields | Object record = JSON.parse($json.choices[0].message.content). String finish from finish_reason. Settings tab → On Error → Continue (using error output). |
| Object present? | If | Require a non-null object that is not an array. False → Check syntax. |
| Required fields? | If | Four Boolean expressions joined by AND. Each operator is is true. False → Check fields. |
| Accept | Edit Fields | status = accepted. Copy ticket_id, trimmed summary and priority. |
| Check fields | Edit Fields | status = invalid_fields. Use the original ID and leave summary empty. |
| Check syntax | Edit Fields | status = invalid_json. Use the original ID and leave summary empty. |
| Result | No Operation | Keep the last item unchanged for inspection. |

### Required fields? in the corrected workflow

Use Expression mode for each value enclosed by double braces. If you type the expression in the editor, omit the leading equals sign that appears in a saved workflow file. Read the field name or output label above each expression.

```text
1. {{ $json.record.ticket_id === $('Settings').first().json.ticket_id }}
2. {{ typeof $json.record.summary === "string" && $json.record.summary.trim().length > 0 }}
3. {{ ["normal","urgent"].includes($json.record.priority) }}
4. {{ $json.finish === "stop" }}
```


### Ask Qwen4

Set **HTTP Request → Method → POST** and **URL** to `https://api.cs.siu.edu/v1/chat/completions`. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth** with the private `SIU_AI_KEY` credential described in the [live steps](walkthrough.md). Set **Send Body** on, **Body Content Type → JSON**, **Specify Body → Using JSON**, **Follow Redirects** off and **Timeout** to 120000 milliseconds. Leave retries off.

The request uses one user message, `reasoning_effort` of `low` and `max_tokens` of 1024. Qwen4 also accepts `high` and `xhigh`. Use `low` here to keep the exercise short. The JSON box uses **Expression** mode.

```text
{{ ({model:"Qwen4-35B-A3B-128K",
  messages:[{role:"user",content:
    "Extract the fictional request as one JSON object. Output only JSON, without Markdown or comments. Fields: ticket_id copied exactly, summary (a non-empty short sentence), priority (normal or urgent). Use normal unless an emergency is stated. Ticket " + $json.ticket_id + ": " + $json.request}],
  reasoning_effort:"low",max_tokens:1024}) }}
```

## Check the supplied example

Run one command from `API/labs/series-02-n8n` after the pinned install. The runner imports the supplied solved workflow into a temporary profile. It checks the normal and fault cases with [these assertions](tests/check.py). It cannot see edits you made in your browser. Compare your own **Result** separately.

Windows PowerShell

```powershell
py -3 verify.py --lab 04
```

WSL Ubuntu, Linux or macOS

```bash
python3 verify.py --lab 04
```

Look for `PASS 04 offline` and `PASS 04 fault`. If an assertion fails, check the first differing node in your workflow against [the solution](solution.md).

## Challenge

In an offline copy, open **Sample reply**. Switch **JSON Output** to **Fixed** and paste the entire object from [data/normal.json](data/normal.json). Replace only the quoted `content` value with `"{\"ticket_id\":\"T102\",\"priority\":\"normal\"}"`. This is the object from [data/missing.json](data/missing.json) encoded as a string. Run and explain which gate fails. Discard the practice copy to restore the original fixture switch.

## Submission

- The original condition and your corrected test.
- A trace of accepted, invalid_fields and invalid_json.
- A check of the final summary against the source request.

Use a short table or annotated screenshots of the result. Give each image a caption and describe the evidence in text. Explain your change and answer this question in your own words. **Can an accepted summary still be inaccurate? Give a concrete example.** Do not submit credentials or exported private profiles.

## Rubric

| Evidence | Points |
| --- | --- |
| Separate the chat envelope from its content. | 25 |
| Repair the field test and retain all checks. | 25 |
| Demonstrate both rejection paths. | 25 |
| Evaluate one accepted or rejected output. | 25 |
| Total | 100 |

## Cleanup

Turn both switches off. Leave the workflow unpublished. Close the browser after recording a sanitized result and stop n8n with Ctrl+C in the terminal. Follow [setup and cleanup](../SETUP.md) for a shared computer.

## Reference

[SIU model guide for Qwen4-35B-A3B-128K](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [n8n import instructions](https://docs.n8n.io/workflows/export-import/) · [HTTP credentials](https://docs.n8n.io/integrations/builtin/credentials/httprequest/) · [If](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if/) · [Edit Fields](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.set/)
