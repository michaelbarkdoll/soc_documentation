# Lab 11 solution · Operating systems simulator

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**P4 needs one tick of work. Why does it wait four ticks in one run and eight in another?** The answer is in the order in which the ready jobs reach the CPU. Follow that order first, then check the arithmetic. The last part shows how to add a scheduling policy and test it with two examples that force different choices.

[Simulator](lab.py) · [Tests](test_lab.py)

From `API/labs`, run `python3 run.py 11 --web` on macOS or Linux, or `py -3 run.py 11 --web` on Windows. Compare `rr 2` with `priority` using **Run experiment**. All results below come from the simulator.

## Why a one-tick job can wait eight ticks

Use 0 as the first tick. A half-open interval [2,4) uses ticks 2 and 3. The next job can start at 4. A dot in the chart shows that the job is off the CPU. The interval table distinguishes waiting from time before arrival or after completion.

```text
Round Robin, quantum 2          Nonpreemptive Priority
tick  0123456789012             tick  0123456789012
P1    ##....##..###             P1    #######......
P2    ..##.....#...             P2    .......###...
P3    ....##.......             P3    ..........##.
P4    ........#....             P4    ............#
```

| Dispatch | Round Robin | Priority |
| ---: | --- | --- |
| 1 | P1 [0,2) | P1 [0,7) |
| 2 | P2 [2,4) | P2 [7,10) |
| 3 | P3 [4,6) | P3 [10,12) |
| 4 | P1 [6,8) | P4 [12,13) |
| 5 | P4 [8,9) | Finished |
| 6 | P2 [9,10) | Finished |
| 7 | P1 [10,12) | Finished |
| 8 | P1 [12,13) | Finished |

Arrival at a quantum boundary precedes requeueing. At tick 2 the ready queue is P2, P3, P1. At tick 4 it is P3, P1, P4, P2. Two two-tick slices precede P4. Priority lets P1 finish. At tick 7 the ready priorities are 1, 2 and 4, so P4 goes last.

Response is first start minus arrival. Turnaround is finish minus arrival. Wait is turnaround minus CPU burst. P2 first waits from 1 to 2, then waits again from 4 to 9. Its response is 1 tick and its wait is 1 + 5 = 6 ticks.

| Policy | Job | Arrival | Burst | First | Finish | Response | Turnaround | Wait |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| RR 2 | P1 | 0 | 7 | 0 | 13 | 0 | 13 | 6 |
| RR 2 | P2 | 1 | 3 | 2 | 10 | 1 | 9 | 6 |
| RR 2 | P3 | 2 | 2 | 4 | 6 | 2 | 4 | 2 |
| RR 2 | P4 | 4 | 1 | 8 | 9 | 4 | 5 | 4 |
| Priority | P1 | 0 | 7 | 0 | 7 | 0 | 7 | 0 |
| Priority | P2 | 1 | 3 | 7 | 10 | 6 | 9 | 6 |
| Priority | P3 | 2 | 2 | 10 | 12 | 8 | 10 | 8 |
| Priority | P4 | 4 | 1 | 12 | 13 | 8 | 9 | 8 |

| Policy | Mean wait | Mean response | Mean turnaround |
| --- | ---: | ---: | ---: |
| RR 1 | 4.25 | 0.75 | 7.50 |
| RR 2 | 4.50 | 1.75 | 7.75 |
| SJF | 4.50 | 4.50 | 7.75 |
| Priority, FCFS or RR 8 | 5.50 | 5.50 | 8.75 |

SJF dispatches P1, P4, P3, P2. Its mean wait equals that of RR 2 although RR 2 starts the average job sooner. All 13 busy ticks are accounted for. Every burst fits in eight ticks, so RR 8 behaves like FCFS here. Priority happens to pick the same order.

For `rr 2 A/0/4/1 B/2/3/1 C/10/1/2` the trace is A [0,2), B [2,4), A [4,6), B [6,7), idle [7,10), C [10,11). B arrives exactly at tick 2 and goes before A. Idle time counts toward elapsed time only.

## Paging, placement and deadlock

| Frames | FIFO faults | FIFO hits | LRU faults | LRU hits |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 9 | 3 | 10 | 2 |
| 4 | 10 | 2 | 8 | 4 |

For FIFO the fifth reference is the first hit disagreement. Page 1 has fallen out of [2,3,4] but remains in [1,2,3,4]. Four frames hit on references 5 and 6, then miss on the final six. Three frames hit on 8, 9 and 12. The higher fault count with extra space is Belady’s anomaly. In `paging 3 1 2 3 1 4 2`, the hit at reference 4 moves page 1 to the end only under LRU. Page 4 then evicts 2 under LRU and 1 under FIFO. The final 2 hits under FIFO. Faults are 4 for FIFO and 5 for LRU.

The default `memory first` leaves holes [8,14) and [22,32) after releasing B. The 12-unit allocation fails with 16 units free because the largest hole holds 10. The map is unchanged. Releasing C merges these holes into [8,32). E takes [8,20).

Use `memory first +A:12 +B:6 +C:8 +D:6 -A -C +E:7`, then replace `first` with `best`. The diagrams give each block’s start and the final exclusive address.

```text
Before E   0 free   12 B   18 free   26 D   32
First fit  0 E   7 free   12 B   18 free   26 D   32
Best fit   0 free   12 B   18 E   25 free   26 D   32
```

| Placement | Remaining [base, size] pairs | Largest hole | Append `+F:9` |
| --- | --- | ---: | --- |
| First | [7,5], [18,8] | 8 | External fragmentation |
| Best | [0,12], [25,1] | 12 | Allocated at address 0 |

In `deadlock P1>P2 P2>P3 P3>P1` the walk P1 → P2 → P3 → P1 repeats. Each blocked process needs a resource held by the next. With one instance per resource, one outstanding request per process and no preemption, none can progress. In `deadlock P1>P2 P2>P3` P3 has no outgoing edge and could release its resource. Blocking alone does not prove deadlock.

## Reference implementation for Highest Response Ratio Next

Work on a copy. Add `from fractions import Fraction` at module scope in `lab.py` and append `"HRRN"` to `POLICIES`. In `schedule` replace the line `if policy in ("SJF", "Priority"):` with the following block, keeping the existing SJF and Priority body under `elif`.

```python
        if policy == "HRRN":
            def ratio(name):
                job = table[name]
                wait = now - job["arrival"]
                return Fraction(wait + job["burst"], job["burst"])
            pid = max(ready, key=ratio)
            ready.remove(pid)
        elif policy in ("SJF", "Priority"):
```

Every candidate is still awaiting first service. Arrival order is stable, so `max` preserves it on ties. Fractions avoid rounding. Only RR limits the slice, so HRRN runs to completion. The command parser and mean table already iterate over `POLICIES`. Add `"hrrn"` to `PROMPTS` and the invalid-command hint for discoverability.

In the first test, A and B both score 1 at tick 0. HRRN picks A by input order. SJF picks A because its burst is shorter. At tick 3, B scores (3 + 4)/4 = 1.75. C has just arrived and scores 1. HRRN picks B while SJF picks C.

The next example rules out a tempting shortcut. At tick 4 B has waited three ticks for eight ticks of work. It scores 11/8. C has waited only two ticks, but needs just one. Its ratio is 3. HRRN picks C even though FCFS would choose B. A solution that simply preserves the arrival order would pass the first test and fail this one.

Add these tests before the main guard in `test_lab.py`. The original seeded test automatically includes HRRN after the policy tuple changes. This second pass computes waits independently of the scheduler’s metric function.

```python
class ResponseRatioTests(unittest.TestCase):
    def test_tie_then_aged_job(self):
        jobs = lab.parse_jobs(["A/0/3/0", "B/0/4/0", "C/3/1/0"])
        self.assertEqual(lab.schedule(jobs, "HRRN")["trace"],
                         [["A", 0, 3], ["B", 3, 7], ["C", 7, 8]])
        self.assertEqual(lab.schedule(jobs, "SJF")["trace"],
                         [["A", 0, 3], ["C", 3, 4], ["B", 4, 8]])
        self.assertEqual(lab.run(None, "hrrn")["Policy"], "HRRN")

    def test_shorter_job_beats_first_arrival(self):
        jobs = lab.parse_jobs(["A/0/4/0", "B/1/8/0", "C/2/1/0"])
        self.assertEqual(lab.schedule(jobs, "HRRN")["trace"],
                         [["A", 0, 4], ["C", 4, 5], ["B", 5, 13]])
        self.assertEqual(lab.schedule(jobs, "FCFS")["trace"][1][0], "B")

    def test_seeded_service(self):
        rng = random.Random(409)
        for _ in range(40):
            jobs = [dict(id=f"J{j}", burst=rng.randint(1, 10),
                         arrival=rng.randint(0, 30), priority=rng.randint(0, 4))
                    for j in range(rng.randint(1, 8))]
            result = lab.schedule(jobs, "HRRN")
            trace = result["trace"]
            self.assertTrue(all(b > a for p, a, b in trace))
            for j in jobs:
                runs = [(a, b) for p, a, b in trace if p == j["id"]]
                self.assertEqual(len(runs), 1)
                start, end = runs[0]
                self.assertEqual(end - start, j["burst"])
                self.assertGreaterEqual(start, j["arrival"])
                wait = end - j["arrival"] - j["burst"]
                self.assertGreaterEqual(wait, 0)
                self.assertEqual(result["jobs"][j["id"]]["wait"], wait)
```

From `labs` run `python3 run.py 11 --test` and `python3 run.py 11 --text "hrrn A/0/3/0 B/0/4/0 C/3/1/0"`. On Windows use `py -3` in place of `python3`. Expect 12 passing tests, then A, B, C with waits 0, 3, 4 in the command-line trace. If the output always looks like arrival order, check that you recompute the ratios after each job finishes.

## Explanation audit and optional extension

The test narrator claims “P4 arrived at 999.” Workload row 4 gives arrival 4. RR 2 Timeline row 5 records P4 [8,9), impossible for a job arriving at 999. This is a deliberately incorrect fixture. Live comments vary. For example, a claim that Priority averages 7.75 ticks of turnaround fails the calculation (7 + 9 + 10 + 9)/4 = 8.75. Use a specific interval and recompute the quantity before trusting a model explanation.

The simulation assumes known burst durations, one CPU, no I/O and free dispatch. For a possible extension, charge one tick only when switching directly to a different job. Leave the first dispatch, redispatch of the same job and resumption from idle free. Choose the next job before charging, advance the clock, queue new arrivals and then record first service. Emit a separate switch interval and recalculate the ready queue at each boundary. Useful work remains 13 ticks. A lower quantum may now delay completion even if early responses improve.

| RR quantum | Useful ticks | Switch ticks | Idle ticks | Completion tick |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 13 | 9 | 0 | 22 |
| 2 | 13 | 6 | 0 | 19 |
| 8 | 13 | 3 | 0 | 16 |

At quantum 2 the last P1 slices run over [16,18) and [18,19). Charging at that final boundary would incorrectly add another tick under this rule.
