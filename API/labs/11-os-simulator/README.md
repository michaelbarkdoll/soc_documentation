# Lab 11. Operating systems simulator

[All labs](../README.md) · [Simulator code](lab.py) · [Invariant tests](test_lab.py)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**Advanced undergraduate · 12–18 hours · Individual or pairs**

A one-tick job arrives at time 4. Under one scheduler it finishes at 9. Under another it finishes at 13. Find the dispatch decision that changes its fate. Then investigate a related surprise in memory management, where adding a page frame can increase page faults.

This lab combines an event-driven CPU simulation, a page-replacement experiment, a contiguous memory allocator and a wait-for graph. A [Qwen4](../../model-guides/qwen4-35b-a3b-128k.md) instructor can explain the trace. You will check that explanation against the simulator and implement an additional scheduling policy. All jobs and resources are simulated in Python. Your operating system's scheduler and memory settings remain unchanged.

**Treat every AI explanation as unverified.** A live trial misstated a First-Come, First-Served metric. Recompute averages from the dispatch times before accepting an explanation. The default FCFS waits are 0, 6, 8 and 8 ticks, giving a mean of 5.5.

Prerequisites include queues, graph traversal, Python functions and introductory operating systems concepts.

## Learning objectives

- Trace CPU dispatches, including arrivals at a time-slice boundary.
- Compute response, waiting and turnaround times from a Gantt chart.
- Explain page faults, external fragmentation and circular waits using small counterexamples.
- Test an AI explanation against known state transitions and invariants.

## Setup

1. Download the entire [labs directory](../README.md). Open a terminal in `API/labs` with Python 3.10 or newer. No external packages are required.
2. Run the offline command and tests. Open the local interface to view the CPU timeline.
3. Keep the **Per job** table beside the chart so every time value is available in text.

**Windows PowerShell**

```powershell
py -3 run.py 11
py -3 run.py 11 --test
py -3 run.py 11 --web
```

**macOS or Linux**

```bash
python3 run.py 11
python3 run.py 11 --test
python3 run.py 11 --web
```

Open the local address printed by the server. Press Ctrl+C in the terminal to stop. In the commands below, Windows users can replace `python3` with `py -3`. All input strings work in the web interface.

A live run makes one Qwen4 request containing the synthetic simulation trace. Connect to the SIU campus network or VPN, then run `python3 run.py 11 --live`. Use the hidden prompt for your own SIU key. Keep credentials and private process details out of the simulated data.

## Walkthrough

### 1. Build the ready queue

The CPU has no context-switch overhead. Each job has one burst and no I/O. A lower numeric priority is more urgent. Equal arrivals retain input order. Time ranges include their start and exclude their end.

| Job | Arrival | CPU burst | Priority |
| --- | ---: | ---: | ---: |
| P1 | 0 | 7 | 3 |
| P2 | 1 | 3 | 1 |
| P3 | 2 | 2 | 2 |
| P4 | 4 | 1 | 4 |

Run `rr 2`. Round Robin allows two ticks per dispatch. At time 2, P2 and P3 are ready before P1 returns to the tail. At time 4, P4 arrives before P2 returns to the queue. Write down the next three dispatches before checking the output.

### 2. Reconstruct the schedule

| Job | Start | End |
| --- | ---: | ---: |
| P1 | 0 | 2 |
| P2 | 2 | 4 |
| P3 | 4 | 6 |
| P1 | 6 | 8 |
| P4 | 8 | 9 |
| P2 | 9 | 10 |
| P1 | 10 | 12 |
| P1 | 12 | 13 |

In the text chart, each `#` denotes one tick of execution. Each dot denotes a tick when that job was off the CPU. Off-CPU time can occur before arrival or after completion, so counting all dots overstates waiting time.

- **Turnaround** equals finish time minus arrival time.
- **Waiting** equals turnaround minus CPU burst for this one-burst model.
- **Response** equals first dispatch minus arrival time.

P4 has turnaround 5, waiting 4 and response 4. For P2, turnaround is 9, waiting is 6 and response is 1. Explain why its response and waiting times differ.

### 3. Compare four policies

```bash
python3 run.py 11 --text "fcfs"
python3 run.py 11 --text "sjf"
python3 run.py 11 --text "priority"
python3 run.py 11 --text "rr 8"
```

First-Come, First-Served selects the oldest arrival. Shortest Job First chooses the shortest ready burst. Priority chooses the most urgent ready job. Those three policies run each dispatched job to completion. Round Robin moves an unfinished job to the back after its quantum.

Under priority scheduling, P1 holds the CPU until 7. P2 and P3 then run before P4, which starts at 12. P4 waits eight ticks, twice its Round Robin wait with a two-tick quantum. Find an example where the mean wait is the same across two policies despite different mean response times.

### 4. Introduce a deliberate idle interval

```bash
python3 run.py 11 --text "rr 2 A/0/4/1 B/2/3/1 C/10/1/2"
```

Each custom job uses `ID/arrival/burst/priority`. Job B arrives exactly when A's first quantum expires. Verify that B runs next. Jobs A and B need seven CPU ticks in total, while C arrives at 10. The interval from 7 to 10 must appear as idle.

## Experiments

### A. Page replacement

```bash
python3 run.py 11 --text "paging 3"
python3 run.py 11 --text "paging 4"
```

Use the default page sequence `1 2 3 4 1 2 5 1 2 3 4 5`. The leftmost frame in each row is the next victim. First-In, First-Out leaves the order unchanged on a hit. Least Recently Used moves the referenced page to the end.

FIFO incurs nine faults with three frames and ten with four. This increase is known as Belady's anomaly. LRU incurs ten and eight respectively. Find the first reference where the two FIFO capacities disagree on a hit. Try a different sequence with `paging 3 1 2 3 1 4 2`.

### B. Memory placement

Run `memory first`. Each free block is a pair giving its base address and length. Before `+D:12`, the two holes hold 6 and 10 units. Their total of 16 exceeds the request, but neither is contiguous enough. Releasing C merges the holes into a 24-unit region.

Compare the final placement in these two runs.

```bash
python3 run.py 11 --text "memory first +A:12 +B:6 +C:8 +D:6 -A -C +E:7"
python3 run.py 11 --text "memory best +A:12 +B:6 +C:8 +D:6 -A -C +E:7"
```

First fit places E at address 0. Best fit places it at 18. Draw the resulting holes and propose a next request that succeeds under only one policy.

### C. Deadlock detection

```bash
python3 run.py 11 --text "deadlock P1>P2 P2>P3 P3>P1"
python3 run.py 11 --text "deadlock P1>P2 P2>P3"
```

Keep the double quotes around the input. Each arrow means the process on the left waits for a resource held by the process on the right. The model assumes single-instance resources, one outstanding request per process and no resource preemption. Explain why the first graph has a deadlock and the second does not.

### D. Implement and audit a new policy

1. Add a nonpreemptive Highest Response Ratio Next policy to `schedule`. At each dispatch, maximize `(waiting + burst) / burst` among ready jobs. Keep arrival order on ties.
2. Add a hand-computed test that distinguishes your policy from SJF. Include an idle interval or a simultaneous arrival.
3. Extend the fixed-seed workload tests to check CPU time conservation, legal start times and nonnegative waits for the new policy.
4. Run a live explanation of one original policy if access permits. Quote one checkable claim and cite its exact timeline row. If working offline, use the deliberately false narration in `test_provider_only_explains`.

## Check your work

- The default workload requires 13 ticks of CPU service. Its two-tick Round Robin mean wait is 4.5 and mean response is 1.75.
- A quantum of 8 produces the same timeline as FCFS for the supplied jobs.
- Every executed interval has positive length. No job runs before it arrives.
- Your new policy passes the original invariants and at least one distinguishing example.

## Deliverables

Submit the extended simulator, tests, two labeled CPU timelines with equivalent text tables, a paging comparison, memory diagrams and wait-for traces. Include a brief audit of one explanation and identify a limitation of the simulated workload.

## Rubric

| Evidence | Points |
| --- | ---: |
| CPU timelines and correctly derived metrics | 20 |
| New scheduling policy and distinguishing test | 30 |
| Paging, allocation and deadlock experiments | 25 |
| Invariant tests and evidence-based explanation audit | 25 |
| **Total** | **100** |

## Extension

Add context-switch cost and compare quanta 1, 2 and 8. Specify whether dispatching the same job twice incurs a cost. Distinguish useful CPU time, overhead and idle time in your output.

## Troubleshooting

- **Unexpected dispatch order** — Check whether arrivals at the exact boundary enter before the preempted job.
- **Input rejected** — Use one to eight distinct job IDs, arrivals from 0 to 100, bursts from 1 to 25 and priority values from 0 to 99. Quantum ranges from 1 to 20.
- **Unexpected deadlock graph** — Keep the entire command argument quoted. Include one holder per waiting process.
- **Conflicting AI explanation** — Recompute the metric from the trace. Record the disagreement without changing the simulated result.
