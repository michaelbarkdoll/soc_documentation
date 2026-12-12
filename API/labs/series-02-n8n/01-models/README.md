# Series 2 · Lab 01. Discover SIU models in n8n

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

**[Start the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**55 minutes** · A browser, a terminal and the pinned local setup. No coding experience required.

A printer in Cedar pauses halfway through a job. Before the help desk asks an AI model how to clarify the symptom, it needs to know whether that model is available. You will stop the workflow when its exact name is missing.

## What you will learn

- Run an inactive workflow from a Manual Trigger.
- Check a model ID against the list available to your key.
- Use a private n8n credential for one clarifying question.

## Before you run

A **workflow** is a set of connected steps. Each box on the canvas is a **node**. A **Manual Trigger** starts one run when you press a button. An **item** is one record traveling along a line. A **model ID** is the full name the gateway expects. A **credential** is a private setting n8n can use to authenticate a request.

Use Node.js 24.15.0 and n8n 2.50.9 from the [local setup guide](../SETUP.md). Start with [starter.json](starter.json). Both workflows are inactive. Run with **Execute**. Keep `live` off for the first two exercises. The offline cases use embedded copies of the fixtures so you can inspect every field. The offline cases need no network service outside n8n.

## Compare three cases

| Run | Action | What to check |
| --- | --- | --- |
| Offline | Repair the starter with live and fault off. | Three IDs are available. The offline result is ready and asks a question about the printer on T101. |
| Offline fault | Turn only fault on. | Two IDs remain. Result says unavailable and question is blank. Neither question node ran. |
| Live SIU | On campus or VPN, attach SIU_AI_KEY to the SIU nodes. Turn only live on. | Check the current model list. If the full ID `Qwen4-35B-A3B-128K` is listed, look for one clarifying question about T101. The count can change. |

## Node settings

Use [solved.json](solved.json) for the full importable diagram, expressions and connections. The tables and editor values below show what to inspect after import. Keep node names unchanged because expressions can refer to them by name.

| Node name | Type | Configuration |
| --- | --- | --- |
| Start | Manual Trigger | No fields to enter. Start one run from the canvas. |
| Settings | Edit Fields | Manual Mapping. Boolean live and fault both false. String wanted = Qwen4-35B-A3B-128K. |
| Live run? | If | Boolean live is true → Discover models. False → Sample list. |
| Discover models | HTTP Request | GET `https://api.cs.siu.edu/v1/models`. Header Auth. Send Body off. Follow Redirects off. Timeout 120000 ms. |
| Sample list | Edit Fields | JSON Output. Select the fault list when fault is true. |
| Read model IDs | Edit Fields | Array ids from data.map(row => row.id). |
| Exact match? | If | Boolean check for the full wanted value in ids. False → Stop safely. |
| Call model? | If | True → Ask Qwen4. False → Sample question. |
| Sample question | Edit Fields | JSON Output containing one fixed response from data/question.json. |
| Read question | Edit Fields | status = ready. Read choices[0].message.content and count the original IDs. |
| Stop safely | Edit Fields | status = unavailable. Leave question empty and record the remaining count. |
| Result | No Operation | Keep the last item unchanged for inspection. |

### Read model IDs in the corrected workflow

Use Expression mode for each value enclosed by double braces. If you type the expression in the editor, omit the leading equals sign that appears in a saved workflow file. Read the field name or output label above each expression.

```text
ids (array)
{{ $json.data.map(row => row.id) }}
```


### Ask Qwen4

Set **HTTP Request → Method → POST** and **URL** to `https://api.cs.siu.edu/v1/chat/completions`. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth** with the private `SIU_AI_KEY` credential described in the [live steps](walkthrough.md). Set **Send Body** on, **Body Content Type → JSON**, **Specify Body → Using JSON**, **Follow Redirects** off and **Timeout** to 120000 milliseconds. Leave retries off.

The request uses one user message, `reasoning_effort` of `low` and `max_tokens` of 1024. Qwen4 also accepts `high` and `xhigh`. Use `low` here to keep the exercise short. The JSON box uses **Fixed** mode.

```json
{
  "model": "Qwen4-35B-A3B-128K",
  "messages": [
    {
      "role": "user",
      "content": "For fictional help desk request T101, “Printer pauses midway”, give one short question to clarify the symptom. Mention the printer. Do not suggest a fix."
    }
  ],
  "max_tokens": 1024,
  "reasoning_effort": "low"
}
```

## Check the supplied example

Run one command from `API/labs/series-02-n8n` after the pinned install. The runner imports the supplied solved workflow into a temporary profile. It checks the normal and fault cases with [these assertions](tests/check.py). It cannot see edits you made in your browser. Compare your own **Result** separately.

Windows PowerShell

```powershell
py -3 verify.py --lab 01
```

WSL Ubuntu, Linux or macOS

```bash
python3 verify.py --lab 01
```

Look for `PASS 01 offline` and `PASS 01 fault`. If an assertion fails, check the first differing node in your workflow against [the solution](solution.md).

## Challenge

Run the trailing-space experiment offline. Check the exact string in **Settings → OUTPUT → JSON** after the run. If the editor removes the space, change `128K` to `128k` instead. Restore the original ID. Which check catches the change?

## Submission

- Your predicted branch and the exact ID you tested.
- Counts and outcomes with and without the requested model.
- One question about T101 and an explanation of whether it adds a diagnosis.

Use a short table or annotated screenshots of the result. Give each image a caption and describe the evidence in text. Explain your change and answer this question in your own words. **Why is an unavailable result safer than picking another model automatically?** Do not submit credentials or exported private profiles.

## Rubric

| Evidence | Points |
| --- | --- |
| Trace the Manual Trigger and list. | 25 |
| Use the exact ID and explain both branches. | 25 |
| Evaluate one question against T101. | 25 |
| Show a safe change and label the source. | 25 |
| Total | 100 |

## Cleanup

Turn both switches off. Leave the workflow unpublished. Close the browser after recording a sanitized result and stop n8n with Ctrl+C in the terminal. Follow [setup and cleanup](../SETUP.md) for a shared computer.

## Reference

[SIU model guide for Qwen4-35B-A3B-128K](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [n8n import instructions](https://docs.n8n.io/workflows/export-import/) · [HTTP credentials](https://docs.n8n.io/integrations/builtin/credentials/httprequest/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [If](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if/)
