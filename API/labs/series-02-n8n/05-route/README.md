# Series 2 · Lab 05. Route uncertain requests with D3-Nano

[Series 2](../README.md) · [Setup](../SETUP.md) · [Glossary](../GLOSSARY.md) · [Test record](../TESTING.md)

**[Start the illustrated walkthrough](walkthrough.md)** · [Solution](solution.md)

[Starter workflow](starter.json) · [Solved workflow](solved.json) · [Word](handout.docx) · [PDF](handout.pdf) · [Instructor slides](instructor.pptx)

**60 minutes** · Lab 04 or equivalent experience with JSON fields, conditions and branches.

A request says “Need help with the lab.” A model can still guess network. Should the help desk act on that guess? You will compare the topic with a separate estimate of whether the request identifies a clear issue.

## What you will learn

- Identify named topic and clarity answers.
- Use a Switch node to select a local queue.
- Send unclear or unsupported requests to a human.

## Before you run

A **classifier** assigns a label from a list. A **predicate** is a yes or no question. D3-Nano returns a score between 0 and 1 for a yes answer. A **threshold** is the minimum score the policy accepts. A **Switch** chooses an output using rules. **Escalation** here means setting a local record aside for human review.

Use Node.js 24.15.0 and n8n 2.50.9 from the [local setup guide](../SETUP.md). Start with [starter.json](starter.json). Both workflows are inactive. Run with **Execute**. Keep `live` off for the first two exercises. The offline cases use embedded copies of the fixtures so you can inspect every field. The offline cases need no network service outside n8n.

## Compare three cases

| Run | Action | What to check |
| --- | --- | --- |
| Offline | Repair the starter with live and fault off. | The network rule matches because 0.96 is at least 0.8. One ticket reaches Network queue. |
| Offline fault | Turn only fault on. | T104 says Need help with the lab. Its network guess has clarity 0.18. The extra output routes it to Human review. |
| Live SIU | On campus or VPN, attach SIU_AI_KEY to the SIU nodes. Turn only live on. | Expect a network suggestion for T102. Use the observed clarity to check the route. A low score or an unsupported topic goes to review. A clear printing suggestion goes to the printing queue. |

## Node settings

Use [solved.json](solved.json) for the full importable diagram, expressions and connections. The tables and editor values below show what to inspect after import. Keep node names unchanged because expressions can refer to them by name.

| Node name | Type | Configuration |
| --- | --- | --- |
| Start | Manual Trigger | Run from Execute. |
| Settings | Edit Fields | Boolean live and fault false. Number threshold = 0.8. |
| Choose ticket | Edit Fields | Choose T102 for normal, T104 for the fault sample. |
| Live run? | If | True → Ask D3-Nano. False → Sample decision. |
| Sample decision | Edit Fields | JSON Output. fault chooses the reordered answers and lower clarity. |
| Read answers | Edit Fields | String topic from the named choice. Number clarity from the named predicate. |
| Route ticket | Switch | Rules mode. Output 1 network. Output 2 printing. Fallback Output Extra Output, named review. Send to all matching outputs off. |
| Network queue | Edit Fields | route = network. Keep the ticket ID and decision evidence. |
| Printing queue | Edit Fields | route = printing. Keep the ticket ID and decision evidence. |
| Human review | Edit Fields | route = review. Preserve the original suggestion for comparison. |
| Result | No Operation | Keep the last item unchanged for inspection. |

### Route ticket in the corrected workflow

Use Expression mode for each value enclosed by double braces. If you type the expression in the editor, omit the leading equals sign that appears in a saved workflow file. Read the field name or output label above each expression.

```text
network
{{ $json.topic === "network" && $json.clarity >= $('Settings').first().json.threshold && $json.clarity <= 1 && $json.clarity >= 0 }}

printing
{{ $json.topic === "printing" && $json.clarity >= $('Settings').first().json.threshold && $json.clarity <= 1 && $json.clarity >= 0 }}
```


### Ask D3-Nano

Set **HTTP Request → Method → POST** and **URL** to `https://api.cs.siu.edu/v1/decisions`. Use **Authentication → Generic Credential Type → Generic Auth Type → Header Auth** with the private `SIU_AI_KEY` credential described in the [live steps](walkthrough.md). Set **Send Body** on, **Body Content Type → JSON**, **Specify Body → Using JSON**, **Follow Redirects** off and **Timeout** to 120000 milliseconds. Leave retries off.

D3-Nano uses `input` and `questions`. The question names `topic` and `clear` must stay in sync with Read answers. The JSON box uses **Expression** mode.

```text
{{ ({model:"D3-Nano",input:$json.request,
  questions:[{"name":"topic","type":"choice","instructions":"Which queue best fits the request? VPN belongs to network.","choices":[{"value":"network"},{"value":"printing"},{"value":"other"}]},
    {"name":"clear","type":"predicate","instructions":"Does the requester identify one specific issue involving a VPN, network or printer?"}]}) }}
```

## Check the supplied example

Run one command from `API/labs/series-02-n8n` after the pinned install. The runner imports the supplied solved workflow into a temporary profile. It checks the normal and fault cases with [these assertions](tests/check.py). It cannot see edits you made in your browser. Compare your own **Result** separately.

Windows PowerShell

```powershell
py -3 verify.py --lab 05
```

WSL Ubuntu, Linux or macOS

```bash
python3 verify.py --lab 05
```

Look for `PASS 05 offline` and `PASS 05 fault`. If an assertion fails, check the first differing node in your workflow against [the solution](solution.md).

## Challenge

With `fault` and `live` off, run the same T102 sample at `0.96` and `0.97`. Record where equality is accepted. Restore `0.8`. As a second test, change the normal sample topic to `printing` without changing its score. Predict which path will run and decide whether that label is supported by the VPN request.

## Submission

- A comparison of the named answers for T102 and T104.
- Both routes with their observed clarity and threshold.
- Your two boundary tests and one risk of an automatic choice.

Use a short table or annotated screenshots of the result. Give each image a caption and describe the evidence in text. Explain your change and answer this question in your own words. **What evidence would you need before using 0.8 with a real support team?** Do not submit credentials or exported private profiles.

## Rubric

| Evidence | Points |
| --- | --- |
| Identify both named answers. | 25 |
| Correct and explain the Switch threshold. | 25 |
| Demonstrate the ambiguous case. | 25 |
| Test the boundary and discuss a risk. | 25 |
| Total | 100 |

## Cleanup

Turn both switches off. Leave the workflow unpublished. Close the browser after recording a sanitized result and stop n8n with Ctrl+C in the terminal. Follow [setup and cleanup](../SETUP.md) for a shared computer.

## Reference

[SIU model guide for D3-Nano](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/d3-nano.md) · [n8n import instructions](https://docs.n8n.io/workflows/export-import/) · [HTTP credentials](https://docs.n8n.io/integrations/builtin/credentials/httprequest/) · [Switch](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.switch/) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/)
