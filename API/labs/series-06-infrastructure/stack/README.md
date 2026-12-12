# Series 6 Linux sandbox

[Series guide](../README.md) · [Client](../02-client/README.md) · [Proxy](../03-proxy/README.md) · [Model server](../04-vllm/README.md) · [Deployment](../09-deploy/README.md) · [Rollback](../10-rollback/README.md)

Use this setup for the stack activities. You can start the offline exercises with Python alone. The local models and failures belong to this sandbox. Do not change SIU settings or direct retry, concurrency, fault or load tests at SIU.

## 1. Choose a dedicated host

A **host** is the computer or virtual machine running the services. A **client** sends requests to them. The Docker containers use the Linux host's network namespace and bind only to its loopback address, `127.0.0.1`. This avoids publishing ports on a LAN. Host networking offers less network separation than a private container network. Run only on a trusted, single-user lab host. A process with administrative access can inspect running processes, memory and the Docker socket.

| Part | Tested configuration | Purpose |
| --- | --- | --- |
| Linux host | WSL 2 Ubuntu 22.04.3, x86-64, AMD Ryzen 9 7950X, 15 GiB assigned | Linux service process and container host |
| Command-line client | Python 3.10.12 on Ubuntu, standard library | Send one request or inspect the deployment |
| Container runtime | Docker Engine 29.10.2, Compose plugin v2.40.3, Buildx v0.29.1 | Build and start the two lab containers |
| Client and proxy images | Python 3.12.12 slim Bookworm pinned by image digest, LiteLLM 1.113.3 with proxy dependencies | Client on 18632 and proxy on 18633 |
| Model server | uv 0.13.15, Python 3.12.16 and vLLM 0.24.0 CPU release wheel | Serve `tiny-local` on 18634 |

Use a Linux x86-64 host with AVX512F and AVX512_BF16 available inside Linux, at least four CPU threads, 12 GiB available RAM before launch and 20 GiB free disk for the full exercise. This conservative CPU recipe uses BF16, a 16-bit floating-point format. The graphics processor is unused. A VM can hide CPU flags even when the physical processor supports them. If the flags are absent, use the offline exercise and move the real model activity to a compatible Linux host. Avoid substituting a fixture for the real model check.

Use a local Linux Docker Engine with a Unix socket and the privileges your instructor assigned. This recipe assumes a working engine with Buildx and Compose installed. See [Docker Engine for Ubuntu](https://docs.docker.com/engine/install/ubuntu/), [host networking](https://docs.docker.com/engine/network/drivers/host/) and the [vLLM CPU guide](https://docs.vllm.ai/en/latest/getting_started/installation/cpu/). Use the lab host's own shell for these commands. Windows and macOS users can run the Python client in their native terminal, but the Linux steps belong on the designated host. For the simplest arrangement, run both in the same Linux shell.

## 2. Check prerequisites before supplying a key

Extract the full ZIP. In the extracted folder, open Bash and enter the directory containing `lab.py` and `stack/`. From the repository root the path is `API/labs/series-06-infrastructure`. Keep the directory together.

```bash
pwd
ls lab.py stack/stack.py
python3 --version
python3 -m pip --version
curl --version
docker version
docker compose version
docker buildx version
grep -m1 '^flags' /proc/cpuinfo | tr ' ' '\n' | grep -E '^(avx512f|avx512_bf16)$'
free -h
df -h "$HOME"
python3 -B stack/test_stack.py
```

Look for client and server Docker versions, two CPU flags and six passing local checks. Verify that ports 18632, 18633 and 18634 are available. Keep 18639 unused for the deliberate mismatch. For the first installation you need access to official Docker, PyPI, GitHub, PyTorch and Hugging Face downloads. The host must reach SIU via campus or VPN to use the gateway. The first image build may take several minutes.

## 3. Supply credentials privately

In Bash, use the same terminal for setup, the exercise and cleanup. Do not use shell tracing, print variables, take a screenshot while entering credentials, put secrets in the ZIP, write an environment file or paste credentials into commands. A **token** is a string used to identify an authorized caller. Generate a new local token for each session. The commands below store it in memory. The SIU key is needed only for gateway tasks and Compose, never to launch vLLM.

```bash
set +x
export S06_TOKEN="$(python3 -c 'import secrets; print("sk-"+secrets.token_hex(32))')"
read -r -s -p 'Private SIU key (hidden): ' SIU_AI_KEY
echo
export SIU_AI_KEY
```

The empty prompt while typing the SIU key is intentional. Press Enter once. A different token on the client and the sandbox causes HTTP 401, which means the request lacks valid authorization. If you need to replace the token, shut down the lab processes first and restart both with the new value.

## 4. Run the two Compose services for Labs 02, 03, 09 and 10

```bash
python3 stack/stack.py up
python3 stack/stack.py status
```

The [controller](stack.py) uses the [Compose recipe](compose.yaml) to build [two image targets](Dockerfile). It waits for each service. Read the values, then verify their relationship.

| Check | Healthy result | Meaning |
| --- | --- | --- |
| `http://127.0.0.1:18633/health/liveliness` | HTTP 200 | LiteLLM is running. No upstream inference is needed. |
| `http://127.0.0.1:18632/health` | HTTP 200 | The lab client is ready. |
| `UID` | 10001 for each service | The service process runs under a non-root user ID. |
| `configured_port` | 18633 | The client points at the proxy's actual port. |

An image is the packaged program. A container is one running instance of that image. The controller injects credentials only after startup. It sends them via standard input to a process in the container, which hands them to the service through a private Unix socket in a temporary memory filesystem. The socket transports bytes between processes. No regular credential file is created. The credentials are absent from the image recipe, Compose configuration, command arguments and Docker inspection metadata. Services run with a read-only root filesystem and a writable temporary directory. Container logging is disabled. Use `status` and the lab's redacted results to diagnose issues.

The [proxy mapping](proxy.yaml) defines one alias, `campus-chat`. The backend uses the `openai/` provider adapter with `Qwen4-35B-A3B-128K` at `https://api.cs.siu.edu/v1` and low reasoning effort. The adapter describes the request format. The request goes to SIU. The local master token authenticates only to your sandbox. Keep the proxy private. Anyone who can use the proxy with its token can consume your gateway allowance.

Run only the command for the exercise you are working on. Lab 02 performs one protected client probe. Lab 03 compares a short direct SIU request with a request through the alias. Record differences in wording, reported usage and elapsed time. Response text can vary.

```bash
python3 lab.py 02 --stack
python3 lab.py 03 --stack
```

If your next activity uses the same deployment, keep it up and use `status` instead of a second `up`.

## 5. Serve a real model for Lab 04

The [setup script](prepare.sh) uses `python3 -m pip` to install the pinned uv tool in `~/.local/share/siu-s06/uv-tools`, creates a dedicated Python environment, obtains the official CPU wheel and verifies all six public model files against recorded SHA-256 digests. A digest is a fingerprint of the file bytes. This lab downloads the [Apache-2.0 SmolLM2-135M-Instruct model](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac) at commit `12fd25f77366fa6b3b4b768ec3050bf629380bac`. No model weights ship in the ZIP.

```bash
bash stack/prepare.sh
bash stack/serve.sh &
s06_pid=$!
```

The [launch script](serve.sh) removes the SIU credential from its environment, sets the local vLLM key and uses only downloaded weights. The ampersand runs the server in the background. Save its process ID immediately so that you can stop only this server. The launch limits the context to 512 tokens, the key/value cache to 1 GiB and concurrent sequences to two. The cache holds intermediate model calculations. Warnings about unavailable GPU extensions can appear in a CPU installation.

Wait for the application startup message. Our first CPU warmup took about one minute. Check once with the following command. If the connection is refused while the weights load, wait for startup and try once more.

```bash
curl --silent --show-error --output /dev/null --write-out '%{http_code}\n' http://127.0.0.1:18634/health
python3 lab.py 04 --stack
```

Expect HTTP 200. An authenticated local `/v1/completions` request to `tiny-local` can continue “The capital of France is” with “Paris.” Check the first factual answer separately from additional text. A local response does not establish an SIU result. Follow the Lab 04 walkthrough to collect the SIU comparison. Do not send the SIU key to vLLM.

## 6. Introduce and roll back one local change

Use the healthy Compose deployment from step 4. Predict which service will report a problem if only the client's target port changes.

```bash
python3 stack/stack.py break
python3 stack/stack.py status
```

The proxy remains on 18633 and returns 200. The client points at 18639 and returns 503, meaning unavailable. The second command exits with status 1 for the unhealthy state. This is the expected fault. Do not alter the SIU URL, authorization, firewall or remote deployment.

```bash
python3 stack/stack.py rollback
python3 stack/stack.py status
```

Rollback recreates only the client with its previous port. Verify HTTP 200 twice, UID 10001 twice and `configured_port=18633`. Follow the assigned Lab 09 or 10 comparison once. Count recovery only after checking both responses.

## 7. Stop this lab only

If you started the model in this shell, verify its process ID with `jobs -l`. When it matches your saved ID, run the first two commands. Skip them if you never started the model. Stop Compose and clear credentials.

```bash
kill "$s06_pid"
wait "$s06_pid"
python3 stack/stack.py down
unset SIU_AI_KEY S06_TOKEN s06_pid
```

The controller checks the project name and lab ownership labels. It removes the two lab containers and leaves Docker, unrelated projects, images and caches alone. The vLLM process is separate. A signal exit during intentional shutdown can produce a nonzero `wait` status. Verify with `docker ps -a --filter label=edu.siu.lab=s06-infrastructure` and `jobs -l`. Expect no remaining lab container or model job. Do not run global cleanup commands. To reclaim lab disk space, use the disposable host's normal retirement procedure after verifying which host you are retiring.

## Troubleshooting

| Symptom | Check and fix |
| --- | --- |
| Docker step fails before startup | Confirm `docker version` includes the server, `docker compose version` reports v2 and `docker buildx version` works. Use a clean local Linux context. Run `docker compose -f stack/compose.yaml config --quiet` to validate structure. |
| Build fails while fetching packages | Confirm network access and enough disk space. Run `docker compose -f stack/compose.yaml build` to inspect public dependency errors. Do not include keys in the command or build arguments. |
| A service fails to become ready | Confirm ports are free and setup completed. Run `python3 stack/stack.py down` before retrying. A healthy process does not guarantee gateway authorization. |
| HTTP 401 | For a local route, check that you kept the original shell and local token. For SIU, confirm campus or VPN and your individual gateway access. Do not paste either credential into a report. |
| HTTP 429 or timeout from SIU | Stop the live exercise. Use the supplied offline fixture. Never reproduce a fault by increasing live traffic. |
| vLLM does not start | Check CPU flags inside the guest, Python and pip availability, free memory, and the six file checks. Confirm the WSL distribution exposes the necessary CPU features. Use an approved Linux CPU host if needed. |
| The browser cannot reach localhost | Keep the service and browser on the same host. A guest's loopback is separate from Windows. Use an instructor-managed loopback tunnel if your lab requires a separate client. Do not change the bind address to expose a service. |

See [LiteLLM proxy configuration](https://docs.litellm.ai/docs/proxy/configs) and the [Compose service reference](https://docs.docker.com/reference/compose-file/services/) for the underlying settings.
