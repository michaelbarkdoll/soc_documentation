"""Exact examples and invariant checks for the model-free simulation."""

import json
import random
import unittest

import lab


class SimulationTests(unittest.TestCase):
    def test_rr_boundary_and_idle(self):
        trial = lab.run(None, "rr 2 A/0/4/1 B/2/3/1 C/10/1/2")
        steps = [(r["process"], r["start"], r["end"]) for r in trial["Timeline"]]
        self.assertEqual(steps, [("A", 0, 2), ("B", 2, 4), ("A", 4, 6),
                                 ("B", 6, 7), ("idle", 7, 10), ("C", 10, 11)])

    def test_worked_example(self):
        rr = lab.schedule(lab.WORKLOAD, "RR")
        priority = lab.schedule(lab.WORKLOAD, "Priority")
        self.assertEqual(rr["jobs"]["P4"]["wait"], 4)
        self.assertEqual(priority["jobs"]["P4"]["wait"], 8)
        self.assertEqual(rr["averages"]["response"], 1.75)
        self.assertEqual(rr["averages"]["wait"], 4.5)
        self.assertEqual(lab.schedule(lab.WORKLOAD, "FCFS"), lab.schedule(lab.WORKLOAD, "RR", 8))

    def test_randomized_fixed_seed_invariants(self):
        rng = random.Random(409)
        for _ in range(40):
            jobs = [dict(id=f"J{j}", burst=rng.randint(1, 10),
                         arrival=rng.randint(0, 30), priority=rng.randint(0, 4))
                    for j in range(rng.randint(1, 8))]
            for policy in lab.POLICIES:
                r = lab.schedule(jobs, policy, 3)
                trace = r["trace"]
                self.assertEqual(trace[0][1], 0)
                self.assertEqual([e for _, _, e in trace[:-1]], [s for _, s, _ in trace[1:]])
                for job in jobs:
                    p = job["id"]
                    bursts = [(a, b) for pid, a, b in trace if p == pid]
                    self.assertEqual(sum(b - a for a, b in bursts), job["burst"])
                    self.assertGreaterEqual(bursts[0][0], job["arrival"])
                    metrics = r["jobs"][p]
                    self.assertGreaterEqual(metrics["wait"], metrics["response"])
                    self.assertEqual(metrics["turnaround"], metrics["wait"] + job["burst"])

    def test_page_fault_anomaly(self):
        values = [[lab.replace_pages(lab.REFERENCES, n, p)["faults"] for n in (3, 4)]
                  for p in ("FIFO", "LRU")]
        self.assertEqual(values, [[9, 10], [10, 8]])

    def test_fragmentation_and_coalescing(self):
        result = lab.allocate(lab.ALLOCATIONS)
        self.assertEqual(result[4]["result"], "external fragmentation")
        self.assertEqual(result[4]["holes"], [[8, 6], [22, 10]])
        self.assertEqual(result[5]["holes"], [[8, 24]])
        self.assertEqual(result[6]["result"], "allocated at 8")
        self.assertEqual(lab.allocate(["+A:33"])[0]["result"], "insufficient space")

    def test_first_and_best_fit_choose_distinct_blocks(self):
        commands = ["+A:12", "+B:6", "+C:8", "+D:6", "-A", "-C", "+E:7"]
        self.assertEqual(lab.allocate(commands, policy="first")[-1]["result"], "allocated at 0")
        self.assertEqual(lab.allocate(commands, policy="best")[-1]["result"], "allocated at 18")

    def test_deadlock_ignores_acyclic_prefix(self):
        self.assertEqual(lab.deadlock({"A": "B", "B": "C", "C": "B"}), ["B", "C", "B"])
        self.assertEqual(lab.deadlock({"A": "B", "B": "C"}), [])
        self.assertEqual(lab.deadlock({"A": "A"}), ["A", "A"])

    def test_all_examples_and_invalid_commands(self):
        for command in [lab.DEFAULT, *lab.PROMPTS]:
            json.dumps(lab.run(None, command), allow_nan=False)
        for bad in ["", "rr 0", "rr 1 A/0/2/0 A/1/2/3", "sjf X", "paging 0", "memory first -Z",
                    "deadlock A>B A>C", "rr 2 A/0/0/0", "quantum"]:
            with self.subTest(command=bad), self.assertRaises(ValueError):
                lab.run(None, bad)

    def test_provider_only_explains(self):
        class Narrator:
            def chat(self, prompt, **kw):
                self.prompt = prompt
                return "P4 arrived at 999."

        api = Narrator()
        r = lab.run(api, lab.DEFAULT)
        self.assertTrue(r["AI explanation"].startswith("Unverified model output."))
        self.assertIn("999", r["AI explanation"])
        self.assertNotIn("999", api.prompt)
        self.assertEqual(r["Per job"][-1]["first"], 8)


if __name__ == "__main__":
    unittest.main()
