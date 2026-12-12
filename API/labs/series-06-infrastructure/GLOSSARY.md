# Series 6 glossary and command reference

[Series guide](README.md) · [Linux sandbox setup](stack/README.md) · [Test record](TESTING.md) · [SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php)

Start with the question you need to answer. The highlighted terms are the ones you will see in this series. The last two sections collect the terminal commands and local addresses.

## What happens when I run a lab?

A **client** is a program that asks for work. A **server** is a program that answers. A **host** is the computer on which a program runs. The terminal client, the practice website and the local model server can all run on the same host.

- **Fixture** means a saved example with an expected result. Each `data.json` has an original input under `base`. The `change` and `edge` objects replace selected fields in a fresh copy of that input. An **edge case** checks a boundary or an unusual value.
- **JSON** is a text format for structured data. A JSON object groups names and values. In a Python dictionary, `d["uid"]` retrieves the value named `uid`. A **Boolean** represents yes or no. JSON writes `true` and `false`. Python writes `True` and `False`.
- **Offline** means the exercise uses local examples. The browser connects only to the practice server on your machine. A simulated HTTP status in that screen comes from a fixture.
- **Live SIU** means one of the supplied tasks contacts the campus API. Record the actual response or failure. A missing connection leaves that check unfinished.
- **Stack** means the services that work together in a deployment. A Series 6 stack exercise contacts real local services. Some also send a short question to SIU. Check the command table before running.
- **Sandbox** means a separate environment for experiments. Use a dedicated, trusted host. Faults, bursts and retry exercises stay there. They do not change the campus gateway.

## How does a request travel?

In [Lab 01](01-trace/walkthrough.md), the client asks a campus model to classify a delay. In [Lab 03](03-proxy/walkthrough.md), a local process can forward the same kind of request.

| Term | Meaning in these labs |
| --- | --- |
| API | An application programming interface specifies how one program can request work from another. |
| Gateway | The SIU service that accepts authorized requests and directs them to available models. |
| HTTP and HTTPS | HTTP defines how clients send requests and receive responses. HTTPS protects that exchange in transit. Use HTTPS for SIU. |
| Method and path | A method names the operation. A path locates the resource. For example, `GET /v1/models` requests a list. `POST` sends data for processing. |
| Endpoint | The method and destination used for an operation. Check both before sending a request. |
| Model ID | The exact name the gateway recognizes, such as `Qwen4-35B-A3B-128K`. |
| Proxy | A service that handles a request on a client’s behalf. Here LiteLLM accepts one local model name and sends a request to the SIU gateway. |
| Alias | A local name such as `campus-chat`. The [proxy configuration](stack/proxy.yaml) maps it to a specific model. |
| Upstream | The next destination for a forwarded request. SIU is upstream of the local LiteLLM proxy. |
| Route | A rule for choosing a destination and request format. An unsupported task should stop locally. |

**Direct path.** Your Python client connects to `https://api.cs.siu.edu` and authenticates with its assigned campus key.

**Proxy path.** Your client connects to LiteLLM on the same Linux host with a separate local token. LiteLLM resolves `campus-chat` and uses its campus credential for the connection to SIU. The local name is meaningful only where you configured it.

### Check a real response

| Task | Method and path | Evidence |
| --- | --- | --- |
| Discover available models | `GET /v1/models` on SIU | Look for the required IDs in `data[].id`. Discovery checks visibility. A real request tests the operation. |
| Ask a chat question | `POST /v1/chat/completions` on SIU or the local proxy | Send `messages` and inspect `choices[0].message.content`. The client checks the expected label and token totals. |
| Represent text numerically | `POST /v1/embeddings` on SIU | Send `input`. Match each `data[].embedding` to its input using `data[].index`. |
| Continue a prompt | `POST /v1/completions` on local vLLM | Send `prompt` and inspect `choices[0].text`. The serving name is `tiny-local`. |

## What counts as a token?

The same word has two meanings here. A **text token** is a piece of a model’s input or output. A **credential token** lets a caller authenticate. Record counts of text tokens. Keep the value of a credential private.

- **Prompt tokens** count the model input. **Completion tokens** count generated output as the service reports it. The **usage** object also includes `total_tokens`. [Lab 01](01-trace/walkthrough.md) checks that the counts add up.
- **Reasoning effort** is a request setting. [SIU Qwen4](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) accepts `low`, `high` and `xhigh`. This series uses `low` for short checks.
- **SIU_AI_KEY** is the name of the environment variable used for the individual SIU credential. An **environment variable** is a value a running process can read. A program started from a shell may inherit the shell’s exported variables.
- **S06_TOKEN** names a fresh local credential. Follow the [private Bash setup](stack/README.md). Keep the credential distinct from the campus key and use it only for the sandbox.
- **Runtime secret** means a private value supplied when a service runs. The client's `mounted` fixture flag represents the availability of a secret. In the real Compose project a private socket passes the values to the process at startup. A **socket** is a communication channel between programs.
- **Redaction** means excluding sensitive details from output. A report can show a response code and elapsed time while omitting request bodies, headers and private identifiers. Never submit your environment, terminal history or secret values.

## What runs inside the Linux sandbox?

[Lab 02](02-client/walkthrough.md) packages a client. [Lab 04](04-vllm/walkthrough.md) serves a small licensed model on a compatible host.

| Term | What to look for |
| --- | --- |
| PowerShell and Bash | Command interpreters. Use PowerShell for native Windows examples and Bash for the Linux host procedures. |
| WSL | Windows Subsystem for Linux. Ubuntu in WSL runs Linux commands on a Windows computer. |
| VM, guest and host | A virtual machine runs a separate operating system called the guest. The computer running that VM is its host. A service installed in the guest sees the guest as its own local machine. |
| Dockerfile | A recipe for building an image. The [Series 6 recipe](stack/Dockerfile) defines a common base and separate client and proxy stages. |
| Image and container | An image packages a program and its dependencies. A container is an instance of that image. Removing a container can leave the image available for later use. |
| Docker Engine and Buildx | Docker Engine manages containers. Buildx builds the images from the recipe. |
| Compose | Docker’s tool for starting and managing related services. The [Compose file](stack/compose.yaml) describes a project named `siu-s06`. |
| YAML | A text format used for configuration. Indentation groups related fields. Valid syntax can still describe an incorrect destination. |
| UID and root | A Linux user ID identifies the account running a process. UID 0 is root. The lab containers run as UID 10001. |
| Dependency pin | A specified release, digest or revision that identifies which component to use. A digest is a hash of file contents. |
| CPU and GPU | A central processing unit executes general instructions. A graphics processing unit can accelerate parallel calculations. The local vLLM recipe uses a CPU. |
| AVX512F and AVX512_BF16 | CPU capabilities required by this particular recipe. Verify both inside the Linux environment that will run the model. |
| BF16 | A 16-bit floating-point format used by the serving process. |
| Weights and inference | Weights hold the model’s learned numerical parameters. Inference uses those parameters to produce an answer. |
| vLLM | The local inference server. It keeps the small model loaded and handles completion requests on port 18634. |
| Model card and license | The [SmolLM2 model card](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) identifies the model and its Apache-2.0 license. The lab downloads a pinned revision. |

## How are a chat answer and an embedding different?

In [Lab 05](05-routing/walkthrough.md), chat produces a text decision about a failed deployment. An **embedding** represents text as a **vector**, an ordered list of numbers. The number of components is the vector’s **dimension**.

**Cosine similarity** compares the direction of two vectors. For example, (1, 0) and (2, 0) point in the same direction and have cosine 1. The vectors (1, 0) and (0, 2) are perpendicular and have cosine 0. The lab ranks the two candidate notes by their similarity to a recovery question. Read the [SIU embedding guide](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen3-embedding-4b.md) for the full request format.

## Why did a request wait or stop?

[Lab 06](06-queue/walkthrough.md) models one job over several attempts. [Lab 07](07-limits/walkthrough.md) shares a limited number of attempts among jobs.

| Term | How to reason about it |
| --- | --- |
| Job and attempt | A job is one piece of work. Each try to complete it counts as an attempt, including the first try. |
| Queue | Pending work. A queued job can have a future time when it becomes eligible to run. |
| Timeout | The caller stopped waiting. It may still be unknown whether the other side completed the work. |
| Retry | Another attempt at the same operation. A delay before a retry is called backoff. The fixture uses a virtual clock, so the waits do not take real time. |
| Retry-After | A response field that can indicate a waiting period. The sample uses two seconds. Observe actual service guidance if a real request is refused. |
| Parked job | A job that has stopped retrying and awaits review. |
| Budget | The total number of attempts the local worker can spend. In Lab 07 the unit is requests. |
| Concurrency and slots | Concurrency counts work active at the same time. Each slot can host one active attempt. A free slot can be reused. |
| Wave | One group of simultaneous attempts in the simulation. |
| Fallback | A second path for completing a job after the primary path fails. Its request also consumes budget. |
| Deferred job | Work held back because the current policy cannot admit it. |

### Read an HTTP status

| Code | Meaning and next step |
| --- | --- |
| 200 | The HTTP operation succeeded. Check the answer separately. |
| 401 | The service could not authenticate this request. Check which credential the route needs without displaying it. |
| 403 | The service refused access. Check assigned permissions and campus or VPN access. |
| 429 | Too many requests. Stop the live exercise. Use the local fixture to practice the retry policy. |
| 503 | Service unavailable. In Lab 09 the local client intentionally returns this when its configured port is wrong. |

See [HTTP status definitions](https://www.rfc-editor.org/rfc/rfc9110#section-15) and [HTTP 429](https://www.rfc-editor.org/rfc/rfc6585#section-4).

## Is the service healthy?

[Lab 08](08-dashboard/walkthrough.md) compares summaries with probes. [Lab 09](09-deploy/walkthrough.md) breaks a local configuration. [Lab 10](10-rollback/walkthrough.md) restores it.

- A **trace** records observations about one operation. **Latency** is the elapsed time between starting a request and receiving its response. One second is 1,000 milliseconds, written `ms`. A **monotonic clock** measures intervals without stepping backward when the time of day changes.
- A **metric** describes a measurable property. A **dashboard** presents selected metrics together. The offline browser uses fictional times. The Lab 08 stack command separately measures local readiness probes.
- A **median** is the middle value in the sorted five-sample exercise. The **95th percentile**, or **p95**, uses nearest rank here. Sort the values, multiply the sample count by 0.95 and round up. For five samples read rank 5. For twenty samples read rank 19. A Python list uses index 0 for rank 1.
- A **probe** is a small test with a checkable response. **Liveness** asks whether a process answers. **Readiness** asks whether it can accept the intended work. A service can answer its health probe while requests exceed a latency target.
- A **deployment** starts services with a given configuration. A **release** is a named version of code or settings. A **rollback** restores a previous configuration. In the fixture, blue and green are release labels. In the actual deployment, rollback recreates the sandbox client with its original port.
- **Teardown** stops and removes the resources created for the lab. Confirm the project name and final state. A **SHA-256 checksum** helps check that a downloaded file contains the same bytes as the reviewed copy.

## Client commands

From the extracted folder containing `API`, run `cd API/labs/series-06-infrastructure` once. The examples below use Linux syntax. In Windows PowerShell replace `python3` with `py -3`. For example, run `py -3 lab.py 01 --web`. Use a two-digit lab number from `01` through `10`. Run a single mode at a time.

| Example | Effect |
| --- | --- |
| `python3 lab.py 01` | Run the original offline fixture. `--offline` works too. |
| `python3 lab.py 01 --change` | Replace the selected field and show the changed result. |
| `python3 lab.py 01 --error` | Demonstrate a controlled local fault. Look for zero remote calls. |
| `python3 lab.py 01 --web` | Start the offline browser exercise. Open the printed address. Press Ctrl+C in that terminal to stop. |
| `python3 lab.py 08 --dashboard` | With the Linux stack running, inspect a snapshot of real loopback health checks. Refreshing the page preserves the same sample. Stop with Ctrl+C. |
| `python3 lab.py 01 --test` | Run this lab’s supplied offline tests. |
| `python3 lab.py 01 --student` | Check your `decide(d)` function in `starter.py` against three inputs. |
| `python3 lab.py 01 --solved` | Check the matching reference function in `solved.py`. |
| `python3 verify.py` | Run the series offline suite. |
| `python3 lab.py 01 --models` | Read the model list on campus or VPN. The shared check verifies both required model IDs. |
| `python3 lab.py 01 --live` | Send the selected lab’s direct SIU task. Lab 05 also requests embeddings. |
| `python3 lab.py 03 --stack` | Exercise a prepared local service. Check the next table for the boundary between local and campus traffic. |

## Local services and cleanup

A **port** selects a service on a host. **Loopback** means `127.0.0.1`, the local machine seen by that service. A browser in a separate VM has its own loopback. Keep every service bound locally.

| Destination | What uses it |
| --- | --- |
| `127.0.0.1:18630` | The offline browser for any one lab at a time |
| `127.0.0.1:18631` | The optional Lab 08 dashboard for actual local service checks |
| `127.0.0.1:18632` | The container client, with readiness at `/health` |
| `127.0.0.1:18633` | The LiteLLM proxy, with liveness at `/health/liveliness` |
| `127.0.0.1:18634` | The vLLM server, with readiness at `/health` |
| `18639` | The intentionally incorrect port for the local fault. Leave it unused. |

| Lab using `--stack` | What the command checks |
| --- | --- |
| 02 | A local container makes one SIU chat request. |
| 03 | Compare direct SIU chat with a second call through the local proxy. |
| 04 | Compare the local vLLM completion with SIU chat. |
| 05 | Use chat through the local proxy and a direct SIU embedding request. |
| 08 | Read local health and aggregate five local client probe times. Run the SIU task separately. |
| 09 | Check local health after the repair. Run the SIU task separately. |
| 10 | Verify restored local health, then compare a direct SIU call with an aliased one. |

Labs 01, 06 and 07 use the direct client. Follow the [Linux setup guide](stack/README.md) before any stack activity. Use the [project controller](stack/stack.py) on the dedicated host only.

| Command | Scope |
| --- | --- |
| `python3 stack/stack.py up` | Build and start the `siu-s06` client and proxy. |
| `python3 stack/stack.py status` | Inspect both HTTP checks, numeric user IDs and the configured client port. |
| `python3 stack/stack.py break` | Introduce the approved local client fault for Labs 09 and 10. |
| `python3 stack/stack.py rollback` | Restore the original client port and verify readiness. |
| `python3 stack/stack.py down` | Remove only the lab’s two Compose containers and confirm their absence. |
| `bash stack/prepare.sh` | Prepare the pinned Linux CPU environment and model for Lab 04. |
| `bash stack/serve.sh` | Serve `tiny-local`. Follow the Lab 04 procedure to track and stop its own process. |

The model server runs separately from Compose. Stop it in the shell that launched it. Follow the [teardown steps](stack/README.md), clear the temporary credentials and leave unrelated containers and images alone.
