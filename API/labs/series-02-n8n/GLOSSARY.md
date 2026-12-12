# Series 2 glossary

[Series 2](README.md) · [Setup and cleanup](SETUP.md) · [Test record](TESTING.md)

Follow a fictional ticket from the canvas to the outbox. To look up a word, use Ctrl+F on Windows or Linux and Command+F on macOS. Each section links to a lab where you can see the terms in action.

## The local workspace

**n8n** is the program that runs the automation. Your browser displays its editor. When you select **Execute**, the n8n process on your computer performs the steps.

**Node.js** runs the n8n software. **npm** is the package manager that downloads it. A **pinned version** means the course names a specific release so you can reproduce the examples. The [setup guide](SETUP.md) uses n8n 2.50.9.

**Terminal** means a window for typing commands. PowerShell is one command interpreter available on Windows. The supplied Python programs start the editor, serve the fictional desk and check reference workflows.

**Runner** means the operating system running n8n in these guides. In a **virtual machine (VM)**, the physical computer is the host and the operating system inside the VM is the guest. **WSL** runs a Linux environment within Windows. Check the runner’s connection before a live task.

**Loopback** is the connection back to the same computer. In `http://127.0.0.1:8765/`, the address `127.0.0.1` means this machine and the **port** number `8765` selects the desk program. The editor uses port `5678`.

**Profile** is a separate local n8n workspace with its own owner account, workflows and saved credentials. Selecting a new `--profile` starts with a new editor database. The local review desk stores its records separately.

## Reading the diagram

Try [Lab 01 · Discover models](01-models/walkthrough.md).

**Workflow** means a connected set of steps. The **canvas** is the diagram where you arrange them. Each square is a **node**, such as **Settings** or **Discover models**. A **connection** is the line along which records move.

**Trigger** starts an execution. A **Manual Trigger** waits for you to press **Execute**. A **Schedule Trigger** describes when a published workflow would start automatically. The course leaves every workflow unpublished.

**Execute** starts a manual run. **Execute step** runs part of a workflow while you inspect a node. **Publish** makes a version available to production triggers. Leave Publish untouched for these exercises.

**Item** is one record moving through the workflow. **Input** is what reaches the selected node. **Output** is what it produces. One item can contain a list of many tickets, so an output count of one can still describe four requests.

**Branch** is one path out of a decision. For example, **Live run?** sends the item to a gateway request when `live` is true and to a supplied example when it is false.

**Starter** is the editable exercise in `starter.json`. Some starters intentionally produce an incomplete result. **Solved workflow** is the reference implementation in `solved.json`. The worked solution explains why a change matters.

**Fixture** is a fixed, fictional example used for a repeatable test. **Offline** means the workflow uses fixtures instead of calling SIU. **Fault** selects a controlled problem. A successful fault test catches the problem and follows the expected safe path. **Live** means the workflow actually calls SIU. A skipped call is untested.

## Talking to the SIU gateway

Try [Lab 02 · Send a chat request](02-chat/walkthrough.md).

**API** stands for application programming interface. It describes how one program asks another to do something. The **gateway** accepts requests and makes permitted models available through a common address.

**VPN** means virtual private network. It provides a connection to campus resources from another location. The computer running n8n needs that access for the SIU tasks.

**HTTP Request** is the node that contacts a service. A **method** describes the action. **GET** asks for data and **POST** sends a request body for processing. An **endpoint** pairs that action with a destination. For example, `GET https://api.cs.siu.edu/v1/models` asks for the model catalog.

**Header** means extra information accompanying a request. **Header Auth** lets n8n add a private authorization header. **Credential** means the saved authentication settings. `SIU_AI_KEY` is the credential’s display name in the editor. The actual key is secret. Only bind it to verified SIU gateway requests.

**Model ID** is the exact catalog name used to select a model. `Qwen4` is a shorthand label. `Qwen4-35B-A3B-128K` is the full ID used by the chat examples.

**Prompt** is the instruction or question you give the model. A **message** pairs text with a **role**. For example, `user` identifies the question and `assistant` identifies the reply. **Reasoning effort** controls how much effort a supported model is asked to spend. The SIU Qwen4 examples use `low`. The model also supports `high` and `xhigh`.

**Response** is what comes back. The **status code** reports the outcome of an HTTP request. A successful response can still contain poorly written advice or missing information. Check the returned fields before using them.

## Reading, mapping and checking records

Try [Lab 03 · Read fictional tickets](03-csv/walkthrough.md) and [Lab 04 · Validate model output](04-validate/walkthrough.md).

**Ticket** is one request for help. Its **ID** gives it a stable identity, such as `T101`. The room and request describe the ticket. Two different IDs can describe similar problems.

**CSV** stands for comma-separated values. The first row names the columns. Each subsequent record contains values for those columns. Open the [course CSV](data/tickets.csv) and find which two tickets mention printing.

**Normalize** means apply the same formatting rules before comparison. For example, trimming outside spaces and using lowercase makes ` Printing ` and `printing` comparable. Preserve the original ticket ID.

**JSON** is a text format for structured data. An **object** groups named fields inside braces. An **array** is an ordered list inside square brackets. A **field** pairs a name with a value. In the example, `tickets` is an array with one object.

```json
{
  "tickets": [
    {"ticket_id": "T101", "room": "Cedar"}
  ],
  "count": 1,
  "reviewed": false
}
```

**Type** describes the kind of value. `"Cedar"` is a string of text. `1` is a number. `false` is a Boolean, which can only be true or false. The quoted string `"false"` is text. Use the Boolean type for the `live` and `fault` controls.

**Index** is a position in an array. Counting begins at zero. In the example, `tickets[0].room` is `Cedar`. In a chat response, `choices[0].message.content` follows the first choice to the assistant’s text.

**Mapping** means putting a value into a named output field. An **expression** computes that value from the current data. In n8n, `{{ $json.room }}` reads the current item’s room. A fixed value would use the same room for every item.

**Parse** means turn formatted text into data the workflow can inspect. **Validate** means check the resulting fields against requirements. A reply can parse as JSON and still lack a required field. An **If** node sends a record down the true or false branch according to a condition.

## Routing and retrying work

Try [Lab 05 · Route uncertain tickets](05-route/walkthrough.md) and [Lab 06 · Retry a batch](06-retry/walkthrough.md).

**Classifier** assigns a label such as `network`. A **predicate** asks a yes-or-no question, such as whether the request clearly describes a problem. D3-Nano can suggest a topic while reporting low clarity.

**Threshold** is a cutoff for a rule. Lab 05 requires clarity of at least `0.8` for an automatic topic route. A score of `0.18` misses that cutoff even if the model suggests a known topic.

**Switch** is a node with multiple possible outputs. A **fallback** catches an item that matches none of the rules. **Escalation** routes an uncertain item to the human review queue. It sends no email.

**Batch** is the number of items a step handles together. A **loop** repeats a group of steps until the work is complete. In Lab 06 the loop handles one unique ticket per turn.

**HTTP 429** means too many requests. A **retry** makes another attempt after a delay. The lab simulates the response and allows one retry. If that fails, the ticket is held for attention. Do not create real traffic to trigger a failure.

**Deduplication** removes repeated records. Lab 06 uses ticket IDs to count one job for two copies of the same ticket. A **receipt** records the ticket and attempt count. `T102/2` represents two attempts on one ticket.

## Finding a source and reviewing a reply

Try [Lab 07 · Retrieve an FAQ](07-faq/walkthrough.md) and [Lab 08 · Review a reply](08-review/walkthrough.md).

**FAQ** means frequently asked questions. Each [FAQ card](07-faq/data/faq.json) has a stable ID and a short passage. **Retrieval** finds candidate passages for a question.

**Embedding** represents text as a list of numbers called a **vector**. **Cosine similarity** compares the directions of two vectors. A larger similarity score can help shortlist passages even when their wording differs.

**Sub-workflow** is a smaller workflow called by another workflow. In Lab 07 it produces a **shortlist**, a smaller group of candidate FAQ cards.

**Reranking** compares the question with the shortlisted passages again. A returned index refers to a position in the shortlist. Look up the source ID at that position before citing it.

**Draft** is proposed wording. A **citation** points to the supporting source, such as `[F2]`. A citation can identify a real source even if the advice fails to answer the question. A person must read both.

**Wait** pauses the workflow until a condition is met. In Lab 08 a reviewer opens a private form and chooses **approve** or **reject**. A simulated decision is useful for checking the branch. Only an actual reviewer demonstrates the human review step.

## Reporting and replay

Try [Lab 09 · Reconcile a weekly report](09-weekly/walkthrough.md) and [Lab 10 · Replay intake](10-replay/walkthrough.md).

**Schedule** describes when a workflow should run and in which time zone. The course uses `America/Chicago`. Testing with **From Run once** exercises the report immediately while scheduled execution remains off.

**Reconciliation** means independently checking that the reported counts agree with the input records. The course CSV contains two printing tickets, one network ticket and one other ticket. The group counts must add up to four.

**Ledger** is the desk’s persistent record of reviews. **SQLite** stores those records in a local database file. A **key** here identifies a row by lab number and ticket ID. For example, Lab 08 and Lab 10 can each store their own decision for T102.

**Outbox** is a local view containing only approved IDs. A rejection still counts as a stored draft. The outbox has no delivery action.

**Replay** means running the same intake again against the same stored records. **Idempotence** means repeating an operation leaves the stored result unchanged. The first capstone pass creates four rows and the second creates zero. Both end with four drafts, three approved IDs and one rejection.

**Audit** means checking evidence for a claim. Look at the stored IDs, decisions and counts. Verify that T104 is absent from the approved list. The model’s summary is a proposed explanation. The ledger determines what actually happened.

Return to [setup](SETUP.md) or [choose a lab](README.md).
