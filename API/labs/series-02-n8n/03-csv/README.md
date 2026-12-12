# Series 2 · Lab 03. Summarize four CSV tickets

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

**[Start the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**60 minutes** · Lab 02 or experience reading item JSON. Start desk.py and n8n in separate terminals.

A supervisor wants a single handoff from four fictional tickets. A convincing sample sentence is already on the screen. Before using it, check whether the workflow actually passed the reported issues to the model.

## What you will learn

- Turn a local CSV file into four items.
- Normalize the fields and collect the rows.
- Send one summary request only after all four rows pass a check.

## Before you run

A **CSV** file stores rows with values separated by commas. The first row names the fields. **Binary** here means file data that n8n has yet to read as rows. **Normalize** means make capitalization and spacing consistent. **Aggregate** means collect several items into one item holding a list.

Use Node.js 24.15.0 and n8n 2.50.9 from the [local setup guide](../SETUP.md). Start with [starter.json](starter.json). Both workflows are inactive. Run with **Execute**. Keep `live` off for the first two exercises. The offline cases use embedded copies of the fixtures so you can inspect every field. The source CSV comes from the local desk. Start it before n8n as shown in the walkthrough.

## Compare three cases

| Run | Action | What to check |
| --- | --- | --- |
| Offline | Repair the starter with live and fault off. | One item contains four tickets. The first request is Printer pauses midway. Two rows concern printing. |
| Offline fault | Turn only fault on. | Four rows arrived but T103 has no request. Result reports incomplete with an empty summary. |
| Live SIU | On campus or VPN, attach SIU_AI_KEY to the SIU nodes. Turn only live on. | One group reaches the model. Compare the summary with two Cedar printing tickets, one Oak VPN issue and one vague Maple request. |

## Node settings

Use [solved.json](solved.json) for the full importable diagram, expressions and connections. The tables and editor values below show what to inspect after import. Keep node names unchanged because expressions can refer to them by name.

| Node name | Type | Configuration |
| --- | --- | --- |
| Start | Manual Trigger | Run from Execute. |
| Settings | Edit Fields | Boolean live and fault both false. |
| Load tickets | HTTP Request | GET http://127.0.0.1:8765/tickets.csv. Authentication None. Options → Response → Response Format File. Put Output in Field data. Timeout 10000 ms. Follow Redirects off. |
| Extract rows | Extract from File | Extract From CSV. Input Binary Field data. Header Row on. Delimiter comma. |
| Normalize | Edit Fields | Manual Mapping. Four String fields with the expressions below. |
| Collect tickets | Aggregate | All Item Data. Put Output in Field tickets. Include All Fields. |
| Four complete? | If | Count four entries and check that each has all four nonempty values. False → Hold batch. |
| Live run? | If | True → Ask Qwen4. False → Sample reply. |
| Sample reply | Edit Fields | JSON Output. Use the fixed sample from data/normal.json. |
| Read handoff | Edit Fields | Read the sentence. Take rows, first_request and printing directly from Collect tickets. |
| Hold batch | Edit Fields | status = incomplete. Show IDs with empty requests and leave the summary blank. |
| Result | No Operation | Keep the last item unchanged for inspection. |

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


### Ask Qwen4

Set **HTTP Request → Method → POST** and **URL** to `https://api.cs.siu.edu/v1/chat/completions`. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth** with the private `SIU_AI_KEY` credential described in the [live steps](walkthrough.md). Set **Send Body** on, **Body Content Type → JSON**, **Specify Body → Using JSON**, **Follow Redirects** off and **Timeout** to 120000 milliseconds. Leave retries off.

The request uses one user message, `reasoning_effort` of `low` and `max_tokens` of 1024. Qwen4 also accepts `high` and `xhigh`. Use `low` here to keep the exercise short. The JSON box uses **Expression** mode.

```text
{{ ({model:"Qwen4-35B-A3B-128K",
  messages:[{role:"user",content:
    "Give a one-sentence handoff for these four fictional tickets. Name Cedar, Oak and Maple. Mention the shared printing issue and avoid inferring a cause. Requests: " + JSON.stringify($json.tickets)}],
  reasoning_effort:"low",max_tokens:1024}) }}
```

## Check the supplied example

Run one command from `API/labs/series-02-n8n` after the pinned install. The runner imports the supplied solved workflow into a temporary profile. It checks the normal and fault cases with [these assertions](tests/check.py). It cannot see edits you made in your browser. Compare your own **Result** separately.

Windows PowerShell

```powershell
py -3 verify.py --lab 03
```

WSL Ubuntu, Linux or macOS

```bash
python3 verify.py --lab 03
```

Look for `PASS 03 offline` and `PASS 03 fault`. If an assertion fails, check the first differing node in your workflow against [the solution](solution.md).

## Challenge

Use a disposable workflow copy with `live` and `fault` off. In **Normalize → room**, change `String($json.room || "")` to `String("  " + $json.room + "  ")`. Keep `.trim()`, run once, then temporarily remove it and run again. Compare **OUTPUT → JSON**, where the quotation marks show extra spaces. Restore the original expression.

## Submission

- A count at Extract rows, Collect tickets and Ask Qwen4 or Sample reply.
- T101 before and after the mapping repair.
- The T103 hold result and a checked handoff.

Use a short table or annotated screenshots of the result. Give each image a caption and describe the evidence in text. Explain your change and answer this question in your own words. **Why does counting rows alone miss the damaged T103?** Do not submit credentials or exported private profiles.

## Rubric

| Evidence | Points |
| --- | --- |
| Trace the file and four extracted items. | 25 |
| Repair and verify normalization. | 25 |
| Show one grouped input and the hold branch. | 25 |
| Compare a handoff against all four rows. | 25 |
| Total | 100 |

## Cleanup

Turn both switches off. Leave the workflow unpublished. Close the browser after recording a sanitized result and stop the two local processes with Ctrl+C in each terminal. Follow [setup and cleanup](../SETUP.md) for a shared computer.

## Reference

[SIU model guide for Qwen4-35B-A3B-128K](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [n8n import instructions](https://docs.n8n.io/workflows/export-import/) · [HTTP credentials](https://docs.n8n.io/integrations/builtin/credentials/httprequest/) · [Extract from File](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.extractfromfile/) · [Aggregate](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.aggregate/)
