# Series 6 · Lab 04 walkthrough. Serve a small model with vLLM

[Series 6](../README.md) · [Student guide and rubric](README.md) · [Solution](solution.md) · [Glossary](../GLOSSARY.md)

**Plan for 90–150 minutes, plus downloads.** Your team is considering a small local model for classroom demonstrations. Before making a recommendation, show that the server can answer a request and that you can check the content independently. Use the capital of France as a fact you can check by hand.

**Linux serving host.** Use an isolated Ubuntu x86-64 host that exposes AVX512F and AVX512_BF16, with at least 12 GiB free RAM and 20 GiB free storage. The CPU recipe uses vLLM 0.24.0 and Python 3.12.16. No GPU is needed. Windows, WSL and Linux clients can do the offline and SIU exercises independently. Run the local comparison beside vLLM on a compatible Linux host. Review the [pinned setup](../stack/README.md) before downloading weights.

## 1. Find the series folder

1. Extract the [Series 6 ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-S06-Illustrated.zip) first. Open `START-HERE.html` and find your lab. If you use a Git checkout, start in the folder containing `API`. Use a working copy so you can keep the supplied files.
2. Choose the environment where the client runs. You need only one environment for your first attempt.

- **Native Windows.** In File Explorer choose **Extract All**. Open the extracted folder containing `API`. Click the address bar, type `powershell` and press Enter. Run `py -3 --version` and `Get-ChildItem`. If only `python` works and it reports a supported version, use `python` in place of `py -3` throughout.
- **Ubuntu on Windows.** WSL means Windows Subsystem for Linux. From PowerShell in that folder run `wsl -d Ubuntu`. In Ubuntu run `pwd`, `ls` and `python3 --version`. Look for `API`. If you started in a different folder, navigate to your extracted copy under `/mnt/c/`.
- **Linux VM.** A virtual machine runs its own operating system. Extract the ZIP inside the guest, open the extracted folder and choose **Open in Terminal**. Run `ls` and `python3 --version`. Use a browser in the guest. A terminal-only host can run the console checks but will need a desktop for the illustrated browser exercise.

3. Use CPython 3.12 where available. Python 3.10 or newer is supported for the client. From the folder that contains `API`, run `cd API/labs/series-06-infrastructure` once. Confirm you see `lab.py` with `Get-ChildItem` or `ls`. Run all remaining commands from here.

## 2. Predict before running the offline fixture

A fixture is a saved example you can repeat. Open [`04-vllm/data.json`](data.json) in a text editor. JSON stores structured values. Read the `base` section first. A later input replaces only the fields listed under `change`.

Look at the space before `Paris` in `text` and the period at the end. Record whether you expect exact string equality and a case-insensitive substring test to agree.

**Write a prediction.** Will a leading space and a final period prevent the answer “ Paris.” from matching paris?

Use these column headings for your notes. Add one row per case. Leave out all credentials.

| Source and format | Ready? | Contains Paris? | Factually correct? |
| --- | --- | --- | --- |
| Your observation | … | … | … |

## 3. Start the offline browser

The browser uses only the fixture. It cannot call the gateway or launch a container. Choose the command for your terminal.

**Windows PowerShell**

```powershell
py -3 lab.py 04 --web
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 04 --web
```

Keep that terminal open. Visit `http://127.0.0.1:18630/` in your browser. This address points to your own machine. For WSL use your Windows browser. In a desktop VM use the guest browser. Check the **Lab 04** number and **Offline practice** label. Tab moves among the buttons and Enter activates one.

**Figure 1. Inspect the exact completion.**

![The fixture supplies a leading space, Paris and a period.](images/start.png)

## 4. Run and read the evidence

Select **Run fixture**. In **Completion**, read the short output. The display trims outside spaces. **Contains Paris** asks whether the character sequence appears anywhere, ignoring capitalization. Keep that test separate from your judgment of the answer.

**Figure 2. Score the completion.**

![The matching text passes the case-insensitive test.](images/result.png)

**Completion** `Paris.` · **Contains Paris** `True`

**Check your arithmetic or reasoning.** The text “ Paris.” contains paris after converting to lowercase. The result is True.

## 5. Change one input

Read `change` in [data.json](data.json). Predict which output fields will move. Select **Change one input** and look for **Changed input** beneath the buttons.

**Completion** `Lyon.` · **Contains Paris** `False`

The text “ Lyon.” lacks paris. The result is False even though it contains a city. Compare the two rows in your notes. Which part of your prediction survived the change?

## 6. Diagnose a local fault

Select **Try a fault**. Find **Local fault**, then check that **Status** says **Stopped safely** and **Remote calls** is **0**. The completion is empty. Check model readiness and output length.

An empty completion gives you nothing to grade. Check model readiness, the prompt and the permitted output length before changing the scoring rule.

Choose **Run fixture** once more to restore the baseline view. The controls select examples in memory. They do not rewrite the data file. Return to the terminal and press Ctrl+C.

## 7. Reproduce the exercise in a terminal

Run one line at a time. The first three correspond to the three browser buttons. The last runs the supplied local tests.

**Windows PowerShell**

```powershell
py -3 lab.py 04
py -3 lab.py 04 --change
py -3 lab.py 04 --error
py -3 lab.py 04 --test
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 04
python3 lab.py 04 --change
python3 lab.py 04 --error
python3 lab.py 04 --test
```

Find the same values you just recorded. The intentional fault should be handled. A Python traceback or failed test needs investigation. Compare the [tests](test_lab.py) and [offline operations](../operations.py) with the fixture before proceeding.

## 8. Implement your decision

Your offline program is [`04-vllm/starter.py`](starter.py). Edit the function `decide(d)` in that file. Return whether the substring paris occurs, ignoring letter case.

1. In your text editor, open `API/labs/series-06-infrastructure/04-vllm/starter.py`. Read the function’s instructions. Remove only the line beginning `raise NotImplementedError`.
2. Write your code inside `decide(d)`, with four spaces for the first level. Return a Boolean. Compare a consistently cased copy of the supplied text with the target. Preserve the original response for manual reading.
3. Save as a Python file, keeping the name `starter.py`. Run the command for your system from the series folder.

**Windows PowerShell**

```powershell
py -3 lab.py 04 --student
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 04 --student
```

Look for `3/3 checks passed` after the base, change and edge rows. An edge case tests a boundary or unusual input. If you see an unexpected value, compare the input with `base` plus that case’s changes. Fix your function and rerun. The offline browser is a reference demonstration. Use `--student` to check your own edits.

## 9. Challenge and explain

Try “Paris is wrong” against your rule. Explain the false positive and propose a stricter test for a one-word answer.

Work locally in a separate scratch file or on paper. Keep the supplied data intact. A server returns a successful HTTP status with a fluent but incorrect sentence. Which check passed? Which evidence would you use to explain the mistake to an instructor?

## 10. Complete the SIU task

Ask Qwen4 for the capital of France. Expect Paris. Compare its chat reply with a completion from the tiny local model.

Connect on campus or via the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). Use your own assigned key in a private terminal. The client can use `SIU_AI_KEY` from its process environment or prompt without echo. Never pass a key as a command argument. Keep keys out of the browser, source, screenshots and reports.

Once per session, use `py -3 lab.py 01 --models` in PowerShell or `python3 lab.py 01 --models` in Linux. Lab 01 provides this shared check for the whole series. It reads `GET https://api.cs.siu.edu/v1/models`. Look for `true` beside `Qwen4-35B-A3B-128K` and `Qwen3-Embedding-4B`. If either is absent, check your assigned access with the [gateway setup instructions](https://soc.siu.edu/resources/ai-api-gateway.php).

The chat path is `POST /v1/chat/completions` with `reasoning_effort` set to `low`.

The exercise gives Qwen4 this question.

> What is the capital city of France? Reply with one word only.

**Direct client only.** Use the paired stack command for the full comparison. It already contains the campus question. Run the command below only if the Linux service is unavailable or your instructor needs a separate client check. Mark the missing stack work as unrun.

**Windows PowerShell**

```powershell
py -3 lab.py 04 --live
```

**Ubuntu in WSL or a Linux terminal**

```bash
python3 lab.py 04 --live
```

For chat, check the short answer against the expected label `PARIS`. Record any mismatch as a failed check. For the paired run compare `vllm.completion`, `vllm.contains_paris` and `direct.answer`. Copy only the short approved excerpt. Mark any withheld text unavailable for manual review. Do not send a loop of requests or recreate a fault against SIU. If you lack campus access, keep the offline evidence and mark the live phase **not run**.

## 11. Run a real vLLM comparison on Linux

A model server is a program that keeps the model available for requests. This small one uses CPU instructions that some laptops and virtual machines lack. Use the [Linux setup guide](../stack/README.md) and a disposable host. From the series folder on that host, check the platform and free resources.

```bash
uname -sm
grep -m1 -oE 'avx512f|avx512_bf16' /proc/cpuinfo
free -h
df -h "$HOME"
```

Require Linux x86-64 and both flags. If either is absent, use a supported lab host. A VM can hide CPU features that exist on the physical machine. Do not report a fixture as a vLLM result.

Read [the setup script](../stack/prepare.sh). It uses uv 0.13.15 to manage the separate Python environment and downloads [SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) under Apache-2.0, revision `12fd25f77366fa6b3b4b768ec3050bf629380bac`. Model weights stay on this host. The ZIP contains the setup recipe.

```bash
bash stack/prepare.sh
```

Wait for the six model files to verify. Do not proceed on a failed checksum. This step needs internet access for downloads and no gateway key.

Use a fresh private Bash session on the dedicated host. From the extracted folder containing `API`, run `cd API/labs/series-06-infrastructure` if you have not already done so. Disable shell tracing, create a new random token for local calls and enter your own SIU key at the hidden prompt. Run one line at a time. The key will not appear as you type.

```bash
set +x
export S06_TOKEN="$(python3 -c 'import secrets;print("sk-"+secrets.token_hex(32))')"
read -rs -p 'SIU key (hidden): ' SIU_AI_KEY
printf '\n'
export SIU_AI_KEY
```

Keep this shell open for the whole exercise. Never print the environment or put either value in a file. The two names identify different credentials. Use `S06_TOKEN` only for the local service and `SIU_AI_KEY` only for SIU.

In this same shell run the following two lines together. The ampersand starts the local server in the background. The second line saves the process ID of that specific job for cleanup.

```bash
bash stack/serve.sh &
s06_pid=$!
```

Wait for startup to finish. Check readiness once with the following local request. A connection failure while the model is still loading means you should wait for startup, then check again.

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:18634/health
```

Once you see 200, run the comparison from the same shell.

```bash
python3 lab.py 04 --stack
```

This uses a completion from `tiny-local` at `/v1/completions` and one SIU chat answer. Compare the result for the small model with the expected city PARIS. Check the SIU reply separately. Neither server health nor matching letters guarantee a factually correct sentence.

**Stop the serving process.** Use `jobs -l` to check that the saved process is still your running Lab 04 job. If it has already exited, skip the two process commands. Otherwise stop that one job and wait for it to finish.

```bash
kill "$s06_pid"
wait "$s06_pid"
```

Run `unset SIU_AI_KEY S06_TOKEN s06_pid`. A final `jobs -l` should show no running Lab 04 job. The dedicated environment and model files under `$HOME/.local/share/siu-s06` remain available for reuse. Follow the scoped [host cleanup notes](../stack/README.md) when retiring the disposable host.

## Finish and check your evidence

Close the browser tab and stop any remaining `--web` terminal with Ctrl+C. Close the dedicated credential session once you finish. Keep your work and notes. Remove private information before sharing.

- Host capabilities, model ID, revision and license.
- The tested text rule and one false positive.
- Health, both model results and a separate factual judgment.

**Explain one limitation.** How would you score a full sentence that mentions two different cities?

[View the 100-point rubric](README.md) · [Compare the worked solution](solution.md)

## If something goes wrong

| Symptom | What to try |
| --- | --- |
| The local model never becomes ready | Check CPU flags, available memory and the pinned Linux setup. |
| A wrong answer passes | Read the whole reply. A substring check only proves that the characters occurred. |
| Cannot open lab.py | Locate the extracted folder containing API. From there run `cd API/labs/series-06-infrastructure` once. |
| Wrong lab opens or the port is busy | Stop your previous lab with Ctrl+C. Do not terminate another user’s service. |
| 401, 403 or a missing model | Check the campus network, VPN and assigned access. Keep your key private. |
| Campus timeout or 429 | Stop the live run. Follow SIU guidance before trying again. Continue with the offline fixture. |

## References

[SIU gateway guide](https://soc.siu.edu/resources/ai-api-gateway.php) · [SIU Qwen4 request settings](https://github.com/michaelbarkdoll/soc_documentation/blob/master/API/model-guides/qwen4-35b-a3b-128k.md) · [SmolLM2-135M-Instruct model card and Apache-2.0 license](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) · [vLLM CPU installation requirements](https://docs.vllm.ai/en/latest/getting_started/installation/cpu/) · [Serving a model online with vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/)
