# AI Gateway Labs validation record

[Lab directory](README.md) · [Offline test runner](verify.py) · [Hosted checks](https://github.com/michaelbarkdoll/soc_documentation/actions/workflows/lab-ci.yml) · [Hermes test record](13-hermes/validation.json)

## Illustrated handouts and Lab 1A · December 12, 2026

The illustrated edition has 15 handouts, 62 pages and 46 screenshots. Every PDF passed the automated PDF/UA and WCAG 2.2 checks in PAC 2026. The Quality and AI panels reported no issues. All 15 passed veraPDF PDF/UA-1. See [individual results and file checksums](PDF-CHECKS.md). The Word sources include native headings, numbered steps, lists, links and alternative text. The earlier Word checker and hosted test results below apply to earlier versions.

The Markdown walkthroughs include **91 screenshots**. The 46 handout views are supplemented by 15 openings from Windows, 15 WSL examples and 15 VirtualBox examples. We captured the lab views in a browser using the HTML and styles returned by the offline runs. Images show the application, with the operating system in each heading identifying where the program ran. The Windows opening for Lab 14 is the no-code practice file. The Linux screenshots for that lab show the optional report and audit comparison.

On Ubuntu 24.04.5 in a VirtualBox 7.2.8 guest, Python 3.12.3 passed 126 tests and 77 web inputs for the numbered projects, plus 16 Lab 1A tests. Each of the three environments also opened all 15 offline applications and submitted a sample. The VM used the changed inputs shown in each guide. The test archive and this edition have the same executable lab code and fixtures. The final edition adds documentation, solutions and screenshots.

From an extracted student ZIP, the 14 numbered labs passed 126 unit tests and 77 local web inputs on both Windows with Python 3.14.5 and WSL Ubuntu with Python 3.10.12. [Lab 1A](01a-build-a-tutor/README.md) passed an additional 16 offline tests on each platform. Run `verify.py` in the labs directory and `tutor.py --test` in the Lab 1A directory to repeat the checks.

A completed Lab 1A reference implementation passed all 19 stage checks, three additional tests, the three exercise repairs and an offline conversation with a simulated model. The starter deliberately leaves the three student functions unfinished.

In two initial live trials, Lab 1A rejected Qwen4's response format and used the local fallback. After clarifying the prompt and keeping the validator unchanged, a completed tutor received three accepted questions on the same fictional scores at hint levels 1, 2 and 3. All used `Qwen4-35B-A3B-128K` with low reasoning effort. These are three observations on one input. Check the source label on every turn.

Human assistive technology review remains open. See the linked hosted checks for native macOS coverage. The offline guest test used the Python labs, including the optional exercises for Labs 13 and 14. It did not install Hermes or repeat the supervised desktop clicks.

## Earlier release · Lab 14 and the expanded collection · December 12, 2026

[Lab 14](14-hermes-desktop/README.md) has a no-code student route and an optional Python comparison for instructors. The [Lab 14 test record](14-hermes-desktop/validation.json) includes model settings, the report checksum, unsuccessful attempts and the scope of each test.

| Environment | What was checked | Result |
| --- | --- | --- |
| Windows (Python 3.14.5), WSL Ubuntu (Python 3.10.12) and a fresh Ubuntu 24.04.5 VirtualBox guest (Python 3.12.3) | Offline launcher, forms and tests for 14 labs | 126 tests and 77 web inputs passed on each. |
| [GitHub Actions run 48999641251](https://github.com/michaelbarkdoll/soc_documentation/actions/runs/48999641251) | Offline suite at [441a546](https://github.com/michaelbarkdoll/soc_documentation/commit/441a546a13e46a7334589594174d9785fa18d130) | All four jobs passed. Python 3.12 ran on macOS, Windows and Ubuntu. Ubuntu 24.04 also ran Python 3.10. |
| Chrome on Windows | Practice page served locally, without gateway access | Wrong counts and an unrelated citation were rejected. The downloaded Markdown contained the checked tally and recommendation. Unchanged allowed just one simulated Save. Reordered and Duplicate Save blocked the action. |
| SIU Qwen4 via the instructor launcher | Tally, recommendation and claim audit | The tally matched 18 unique tickets and six Cedar printing requests. The audit rejected a faulty counting rule. The report mentioned Maple ticket R202 before correcting itself, so the citation check flagged the response. |
| Hermes Agent 1.0.2 in Ubuntu, SIU Qwen4 at low effort | Embedded chat and file previews | Both chat turns completed. The tally matched. A 55-word draft was labeled 60 words. In separate previews a wrong weekday and an incorrect room assignment were caught before saving. |
| Hermes Webapp 1.0.2 in Chrome connected to the Ubuntu guest | Both student chat prompts in one session, Qwen4 at low effort | The table, six Cedar IDs and busiest date matched. The draft cited R201 and R210 but suggested clearing print jobs. No action was taken. The relay stripped the default tools before forwarding requests. An empty generic tool list in the test configuration did not disable every Webapp action. |
| Hermes file tools in the guest, SIU Qwen4 | The final run used the guide's two file prompts, a reviewed recommendation and a 6,144-token output limit. | Five requests completed. Only reads were offered before review. After approval, Hermes checked the destination and created one `weekly-report.md`. Its contents matched the preview byte for byte. The input hash was unchanged. |
| Supervised Ubuntu guest with SIU Holo4 | Real indexed click in the GTK practice window | One approval produced one `EVENT Save`. A subsequent request containing two images was blocked by the test relay. The click had already happened. No retry was needed. |

The guest used a temporary, restricted relay on the Windows host. The SIU key remained on that host. The relay's safeguards are specific to the trial. Do not assume a stock installation will block every unwanted request. The Webapp showed **Providers & Keys → Advanced → Custom Endpoints**, **Actions** and a single **File Operations** switch for read, write, patch and search. The file creation and real click used embedded Hermes in the guest. The Webapp trial covered chat and menu navigation. Native Hermes Desktop installers and direct credential setup on Windows, macOS and Linux remain unverified.

The Lab 14 PDF passed veraPDF PDF/UA-1 and the PAC 2026 PDF/UA and WCAG 2.2 checks. PAC reported no Quality or AI issues. Word's Accessibility Checker reported “Good to go.” The two handout pages and 13 instructor slides with notes were visually reviewed. All 42 teaching downloads across 14 labs matched the reviewed SHA-256 hashes. A human assistive technology review remains open.

## Original Labs 01–13 · December 12, 2026

All 13 labs completed an offline demonstration, local web form checks and two live SIU gateway cases. The results below apply to the included examples. A completed API request can still return a wrong answer. Use the independent checks in each guide.

| Environment | Verified scope | Result |
| --- | --- | --- |
| Windows, Python 3.14.5 | Command line, tests and local HTTP forms | 116 tests and 74 inputs passed |
| Ubuntu 22.04 under WSL, Python 3.10.12 | Same suite on the minimum Python line | 116 tests and 74 inputs passed |
| Ubuntu 24.04 under VirtualBox 7.2.8, Python 3.12.3 | Fresh x86-64 guest with a separate copy of the code | 116 tests and 74 inputs passed |
| [GitHub-hosted macOS, Windows and Linux](https://github.com/michaelbarkdoll/soc_documentation/actions/runs/48990072652) | Python 3.12 on all three systems, plus 3.10 on Ubuntu 24.04 | All four jobs passed at [f628152](https://github.com/michaelbarkdoll/soc_documentation/commit/f628152984d6345d158c9a01820df11f6a23a9ca). Each ran the full offline suite. |
| Chrome on Windows | Manual browser interactions in four offline projects | The second hint retained prior history, the step-free route displayed 628 m, the timeline showed P4 dispatched at tick 8 and the stale Save proposal stopped. |
| SIU gateway from Windows | 13 default and 13 alternate runs | 26 completed runs with 45 successful responses |
| Lab 12 container | Docker build on Ubuntu 24.04, non-root UID 65534, networking disabled at runtime | 9 tests passed. VPN search returned D1, FIFO search D2 and vision returned Cancel then Save. No API requests. |
| Lab 13 real desktop | Ubuntu 24.04.5 guest with X11, GTK 3, Openbox and AT-SPI | A supervised Save action was independently verified. See limits below. |

### Repeat the offline checks

From `API/labs` run `py -3 verify.py` on Windows or `python3 verify.py` on macOS or Linux. No external packages, network access to SIU or key are required. The suite uses ephemeral loopback ports. It checks the JSON report, runs each lab's unit tests, loads the default and every sample in the local web interface, compares the loaded text to its fixture, submits each form and verifies rejection of a missing form token. It does not grade the educational quality of a response.

## Live cases

Run the default with `python3 run.py 08 --live` and the alternate with `python3 run.py 08 --live --text "From Gate to Library"`. On Windows replace `python3` with `py -3`. Change the lab number and use the first alternate in each lab's **Load a sample input** list, except in Lab 12 where the paired input appears below. The response count is shown as default plus alternate. Counts exclude exploratory retries and the separate desktop investigation.

| Lab | Alternate input or topic | Responses | Observation |
| --- | --- | --- | --- |
| [01](01-tutor/README.md) | Hint 2 with prior history | 1 + 1 | Both hints addressed the boundary error. The intentionally broken function passed 3 of 6 cases. |
| [02](02-help-desk/README.md) | Classroom outage | 2 + 1 | The VPN ticket went to the network queue. The classroom outage went to review. |
| [03](03-semantic-search/README.md) | Print an assignment | 1 + 1 | Over five questions, TF-IDF ranked the correct passage first once and embeddings did so four times. Mean reciprocal ranks were 0.200 and 0.867. |
| [04](04-ask-your-database/README.md) | Spring 2026 open seats | 1 + 1 | Enrollment and open-seat queries matched the reference rows. Fall totals were CS101 49, CS201 42 and CS240 37. |
| [05](05-knowledge/README.md) | Reasoning settings | 3 + 3 | The off-campus question selected A1. The reasoning question selected C1. |
| [06](06-vision/README.md) | `alt` | 2 + 2 | Holo4 identified Cancel before Save. Label F1 was 1.0 and both order checks passed. The description still needs a human reader. |
| [07](07-code-review/README.md) | `catalog` | 1 + 1 | The model identified two labeled grade defects and three catalog defects without false positives on those two examples. |
| [08](08-navigator/README.md) | Gate to Library with stairs allowed | 1 + 1 | The step-free route measured 628 m. Allowing stairs reduced the route to 520 m. |
| [09](09-research/README.md) | Does a cache always reduce latency? | 4 + 4 | The narrow search missed S2 on the first question. Expanding it recovered the missing evidence. |
| [10](10-reasoning/README.md) | `logic 1` | 3 + 3 | All three efforts returned three probes on the search task. The independent scorer also accepted all three logic answers. |
| [11](11-os-simulator/README.md) | `rr 1` | 1 + 1 | With a quantum of two, P4 waited 4 ticks versus 8 under priority scheduling. A generated FCFS comparison contained a numerical error. |
| [12](12-platform/README.md) | Paired code and vision jobs | 1 + 3 | The VPN search returned D1. The second trial routed one code job and one vision job. Both completed and peer history remained empty. |
| [13](13-hermes/README.md) | `cancel` | 1 + 1 | Holo4 selected Save at index 17 and Cancel at 11 in separate simulations. Neither sent desktop input. |

For the second Lab 12 run, use this complete input as one string.

```text
auto What is a Python list comprehension? | vision Read the two buttons left to right.
```

### Cases worth discussing in class

- **Lab 03** has five labeled questions. The first-place counts measure this collection. Use held-out queries before drawing conclusions about other material.
- **Lab 10** exercised `low`, `high` and `xhigh` on `Qwen4-35B-A3B-128K`. Two tasks do not establish a ranking of reasoning levels.
- **Lab 11** produced a claim that FCFS mean turnaround was 7.75 ticks. Recomputing it gives 8.75. The mean wait is 5.5. The simulator labels model commentary as unverified. A short output budget also truncated a quantum-one explanation. The rerun completed with a 2,048-token allowance.
- **Lab 13** used Hermes Agent 1.0.2 through its embedded `AIAgent` interface, `cua-driver` 0.52.0 and a temporary host relay restricted to SIU Holo4 and the mock task. The SIU key stayed on the host. The guest logged exactly one `EVENT Save` after one approval. A request with two screenshots returned HTTP 400 **after** the click had occurred. A fresh attempt with one image and an accessibility-tree follow-up completed with three HTTP 200 responses. Inspect the application before retrying an uncertain action.

## Earlier teaching files and accessibility for Labs 01–13

- **13 Word handouts.** Word’s Accessibility Checker reported “Good to go” for every document. The files use a single first-level heading, nine second-level headings, native lists, descriptive links, document titles, English language metadata and 12-point or larger text.
- **13 two-page PDFs.** All passed the PDF/UA-1 check in veraPDF. PAC 2026 reported that its PDF/UA and WCAG 2.2 requirements were fulfilled for each file, with no Quality or AI warnings. Findings in earlier versions were resolved before the final check.
- **13 PowerPoint decks.** Each has eight slides with speaker notes. All 104 slides and 26 handout pages were visually reviewed. No PAC result applies to PowerPoint or Word.
- **39 public downloads.** Each file downloaded from the GitHub links used for the course matched the SHA-256 digest of its locally checked copy.

## Remaining validation

- A human review with assistive technology, including screen-reader reading order and keyboard navigation, is still needed before claiming full accessibility conformance. Recheck any instructor edits and PDF re-exports.
- The student command-line setup for Hermes with a direct credential, native Windows or macOS desktop drivers, Apple silicon guests and a real Cancel action remain unverified. Only the supervised Ubuntu Save trials established actual desktop actions.
- Live tests used the SIU gateway from the Windows host. The offline checks do not establish live connectivity on other networks, client machines or VPN configurations. Test with your own authorized account before class.
