# Course planner glossary

[Series guide](README.md) · [First exercise](01-connect/walkthrough.md)

**API**  A set of agreed requests and replies that lets two programs exchange information.

**API key**  A private value that tells the gateway who may send requests.

**Approval**  A reviewer’s permission to keep a proposal in this exercise. It never enrolls anyone. See Lab [10](10-approval/walkthrough.md).

**Argument**  A value supplied to a function, such as the list of completed courses. See Lab [04](04-tools/walkthrough.md).

**Attempt budget**  The largest number of times a step may ask for a reply. See Lab [08](08-routing/walkthrough.md).

**Capstone**  A project that combines several earlier skills. See Lab [12](12-capstone/walkthrough.md).

**Checkpoint**  A saved copy of graph state that can be loaded later. See Lab [09](09-memory/walkthrough.md).

**Chunk**  A smaller excerpt produced by a text splitter. See Lab [05](05-documents/walkthrough.md).

**Citation**  A pointer that lets a reader locate and check a claim against its source. See Lab [06](06-search/walkthrough.md).

**Clarification**  A question that asks for information missing from a request. See Lab [08](08-routing/walkthrough.md).

**CLI**  A command-line interface. Type a command and read the printed response.

**Client**  The Python object that sends a request and receives a reply. See Lab [01](01-connect/walkthrough.md).

**Conditional edge**  A connection that chooses the next node using a function of the current state. See Lab [08](08-routing/walkthrough.md).

**Cosine similarity**  A score for the alignment of two vectors. Larger scores mean more similar directions. See Lab [06](06-search/walkthrough.md).

**Deterministic**  A rule that returns the same answer whenever the same inputs are supplied.

**Document**  A LangChain object that carries text and facts about its source. See Lab [05](05-documents/walkthrough.md).

**Edge**  A connection that determines which node runs next. See Lab [07](07-graph/walkthrough.md).

**Embedding**  A list of numbers representing a piece of text for comparison. See Lab [06](06-search/walkthrough.md).

**Environment variable**  A named setting a process can read at runtime. SIU_AI_KEY is the optional setting for your private key.

**Fixture**  Saved example data that lets you repeat a test without contacting a service. See Lab [01](01-connect/walkthrough.md), [08](08-routing/walkthrough.md).

**Gateway**  The SIU service that accepts authorized requests and routes them to models. See Lab [01](01-connect/walkthrough.md).

**Graph**  A set of processing steps and the paths between them. See Lab [07](07-graph/walkthrough.md).

**Guard**  A condition checked before allowing an action. See Lab [12](12-capstone/walkthrough.md).

**In-memory saver**  A temporary store that disappears when the program exits. See Lab [10](10-approval/walkthrough.md).

**Interrupt**  A pause that stores work until a matching reply arrives. See Lab [10](10-approval/walkthrough.md).

**Invoke**  A method that runs a step and returns its complete result. See Lab [02](02-messages/walkthrough.md).

**Isolation**  Updating one thread leaves the other thread’s saved values intact. See Lab [12](12-capstone/walkthrough.md).

**JSON**  A text format for structured values such as objects, lists, numbers and strings. See Lab [03](03-requests/walkthrough.md).

**LangChain**  A Python toolkit that connects prompts to language models and helper functions. See Lab [01](01-connect/walkthrough.md).

**LangGraph**  A Python framework for linking steps, routing choices and saving progress.

**Loopback**  The local network address 127.0.0.1. A server listening there accepts requests from the same machine.

**Metadata**  Information about text, such as a course code or a file path. See Lab [05](05-documents/walkthrough.md).

**Native tool call**  A structured request in the model response identifying a tool and its arguments. See Lab [04](04-tools/walkthrough.md).

**Node**  A function that reads the current state and returns updates. See Lab [07](07-graph/walkthrough.md).

**Offset**  The number of characters before an excerpt. The first character is at offset zero. See Lab [05](05-documents/walkthrough.md).

**Prerequisite**  A course that must be completed before a later course. Here CS201 comes before CS301.

**Process**  A running copy of a program with its own memory. See Lab [09](09-memory/walkthrough.md).

**Prompt**  Instructions and input sent to a model to request an answer.

**Pydantic**  A Python library that checks data against declared types and rules. See Lab [03](03-requests/walkthrough.md).

**Read-only**  A lookup that examines data without modifying courses or enrollment. See Lab [04](04-tools/walkthrough.md).

**Reducer**  A rule for combining an update with an existing field. Here, add appends each visited node to the path. See Lab [07](07-graph/walkthrough.md).

**Reranker**  A model that compares a query with each shortlisted text and returns a new order. See Lab [06](06-search/walkthrough.md).

**Resume command**  A message that supplies the reviewer’s answer to a paused graph. See Lab [10](10-approval/walkthrough.md).

**Retry**  An additional attempt to complete the same operation. See Lab [11](11-debug/walkthrough.md).

**Role**  A label that tells the model who supplied each message. See Lab [02](02-messages/walkthrough.md).

**Schema**  A description of the allowed fields, types and values in a record. See Lab [03](03-requests/walkthrough.md).

**Snapshot**  A view of saved graph values, pending work and interrupts for one thread. See Lab [12](12-capstone/walkthrough.md).

**SQLite**  A database stored in a local file. Two processes can open it in turn to save and restore the same conversation. See Lab [09](09-memory/walkthrough.md).

**State**  The shared fields that carry a request and its results. See Lab [07](07-graph/walkthrough.md).

**Stream**  A sequence of answer pieces delivered as they become available. See Lab [02](02-messages/walkthrough.md).

**Strict validation**  A check that rejects incompatible data types instead of converting them. See Lab [03](03-requests/walkthrough.md).

**Synthetic data**  Made-up records created for practice. The courses in these labs belong to a fictional institution.

**Template**  A reusable message with named spaces for values such as the course code. See Lab [02](02-messages/walkthrough.md).

**Thread ID**  A label used to find one conversation’s checkpoints. It does not grant permission to view them. See Lab [09](09-memory/walkthrough.md).

**Timeout**  A request did not return a result in the allowed time. This exercise simulates that condition. See Lab [11](11-debug/walkthrough.md).

**Tool**  A named function the application can make available to a model. See Lab [04](04-tools/walkthrough.md).

**ToolException**  A LangChain exception a tool can raise to report a controlled failure. See Lab [11](11-debug/walkthrough.md).

**Trace**  An ordered record of the steps taken and their results. See Lab [11](11-debug/walkthrough.md).

**Virtual environment**  A separate Python installation directory that keeps project dependencies together.

**WSL**  Windows Subsystem for Linux. It lets you run Linux tools inside Windows.
