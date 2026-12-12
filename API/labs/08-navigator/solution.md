# Lab 08 solution · Campus navigator

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**Why can a correct shortest-path search send someone the wrong way?** Suppose the student needs a route without stairs and Union is closed. A 628 m route looks promising until you check which buildings it visits. Try the five requests yourself first, then compare the details below.

[Graph](lab.py) · [Tests](test_lab.py)

## A. Compare five trips

Run `py -3 run.py 08 --web` in `API/labs` on Windows or `python3 run.py 08 --web` on macOS or Linux. Replace the complete input each time. Read the two rows under **Search comparison**. The visit order counts nodes removed from the priority queue for processing, including the destination. The route is a different list, reconstructed from predecessors.

For the table below, G means Gate, H Hall, Q Quad, S Studio, L Library, U Union, M Museum, D Garden and C Cafe. The comparison columns give count followed by order. The test graph is undirected.

| Input | Shortest path and length | Dijkstra | A* |
| --- | --- | --- | --- |
| From Gate to Library | G H Q S L, 520 m | 9, G H D U Q S M C L | 5, G H Q S L |
| From Gate to Library without stairs | G U M L, 628 m | 9, G H D U Q M C S L | 7, G H Q D U M L |
| From Gate to Library without stairs and avoid Union | G D C L, 658 m | 7, G H D Q C S L | 6, G H Q D C L |
| From Hall to Studio avoid Quad | H U M S, 520 m | 7, H D G U M C S | 6, H D U G M S |
| From Quad to Quad | Q, 0 m | 1, Q | 1, Q |

The direct path costs 4 × 130 m. Removing stairs excludes both directions of Q–S. Each diagonal costs ceil(√(130² + 130²)) = 184 m. The north trip is 184 + 260 + 184 = 628 m. Closing Union forces the southern detour of 184 + (260 + 30) + 184 = 658 m. Hall to Studio via Union and Museum costs 130 + 260 + 130 m. For Quad to Quad the single vertex is a valid path with no legs. An unreachable goal has an empty path and no distance.

A* prioritizes cost so far plus a lower bound. Each edge cost is at least its Euclidean length, and detours add nonnegative cost. By the triangle inequality, even a path of many edges cannot be shorter than the straight line between its endpoints. Flooring that distance preserves the lower bound. Dijkstra uses zero for the remaining cost. Equal-cost alternatives can select different predecessors when the order of ties changes. When two routes differ, add the edge weights for each and check that both totals are minimal. A* ties Dijkstra on the fifth case.

## B. Verify the interpretation before trusting the route

I described one trip in three ways. Before looking at any model output, I wrote down the same four expected fields for all three.

1. “Please take me from Gate to Library with no steps and skip Union.”
2. “Starting at Gate, reach Library on a step-free route that avoids Union.”
3. “Union is closed. From Gate I need to reach Library without using stairs.”

`start=Gate`, `end=Library`, `step_free=true`, `avoid=Union`. Check those four values separately from the route calculation. A reply with `avoid=null` and three correct fields has field accuracy 3/4. The trip still violates the request. It yields 628 m and enters a closed vertex. If stairs are permitted in error, 520 m is possible despite the Union closure. A model can also decline a paraphrase. Record it separately. The strict offline grammar rejects these paraphrases. Use these expected fields to check an actual response if you have one. These are predictions for the three requests.

## C. Close one road without closing a whole building

In a **copy** of `08-navigator/lab.py`, replace `build_graph` with the following. This version accepts one optional road closure, rejects non-roads and treats closing an already filtered road as harmless. The original interface and route defaults are preserved.

```python
def build_graph(plan, closed_edge=None):
    blocked = None
    if closed_edge is not None:
        if (not isinstance(closed_edge, (tuple, list))
                or len(closed_edge) != 2
                or any(not isinstance(x, str) for x in closed_edge)):
            raise ValueError("Provide two place names for the closed edge.")
        blocked = frozenset(closed_edge)
        if not any(frozenset((a, b)) == blocked for a, b, _, _ in ROADS):
            raise ValueError("Unknown road.")
    graph = {place: {} for place in NODES if place != plan["avoid"]}
    for a, b, stairs, extra in ROADS:
        if a not in graph or b not in graph or (stairs and plan["step_free"]):
            continue
        if frozenset((a, b)) == blocked:
            continue
        meters = math.ceil(math.dist(NODES[a], NODES[b])) + extra
        graph[a][b] = graph[b][a] = meters
    return graph
```

The key detail is that a road has no preferred direction. A `frozenset` gives the same value for either ordering of its two endpoints. The closure check happens before either direction is inserted. The nearby roads remain usable.

Save the next block as `test_closure.py` alongside that copy and the original `test_lab.py`. Run `python3 -m unittest -v` there or `py -3 -m unittest -v` on Windows. The original 12 tests and the four new ones should pass.

```python
import math
import unittest
import lab
from test_lab import oracle

class RoadClosure(unittest.TestCase):
    def setUp(self):
        self.plan = lab.parse_local(lab.DEFAULT)

    def test_no_invalid_roads(self):
        for pair in [("Gate", "Library"), ("Gate", "Moon"),
                     ("Gate", "Gate"), "Gate", ("Gate",)]:
            with self.assertRaises(ValueError):
                lab.build_graph(self.plan, pair)

    def test_both_orders_and_alternate(self):
        for pair in [("Gate", "Union"), ("Union", "Gate")]:
            g = lab.build_graph(self.plan, pair)
            self.assertNotIn("Union", g["Gate"])
            self.assertNotIn("Gate", g["Union"])
            for heuristic in (False, True):
                r = lab.shortest(g, "Gate", "Library", heuristic)
                self.assertEqual(r["Distance (m)"], 658)
                self.assertEqual(r["Path"], ["Gate", "Garden", "Cafe", "Library"])

    def test_isolated_destination(self):
        g = lab.build_graph(self.plan)
        for neighbor in list(g["Library"]):
            del g[neighbor]["Library"]
        g["Library"].clear()
        for heuristic in (False, True):
            r = lab.shortest(g, "Gate", "Library", heuristic)
            self.assertEqual(r["Path"], [])
            self.assertIsNone(r["Distance (m)"])

    def test_closed_graph_against_oracle(self):
        for a, b, _, _ in lab.ROADS:
            g = lab.build_graph(self.plan, (a, b))
            for (u, v), expected in oracle(g).items():
                for h in (False, True):
                    answer = lab.shortest(g, u, v, h)
                    cost = expected if math.isfinite(expected) else None
                    self.assertEqual(answer["Distance (m)"], cost)
```

## How to interpret a failure

The default trip avoids stairs. Closing Gate–Union in the test makes a northern route unavailable. The 658 m southern route remains open, even though both Gate and Union still exist. The separate isolation test deliberately cuts every Library connection. A failure there often means the destination was left in a neighboring adjacency list. In the last test, an independent algorithm calculates all-pairs distances. Comparing both searches against that result catches a shared mistake even if the two searches agree with each other.

## Optional extension. Measure time instead of distance

With travel time in seconds and speeds bounded by 2 m/s, use straight-line distance divided by 2 m/s. For a counterexample put A, B and C on one line 100 m apart. Direct A–C costs 120 s, while A–B and B–C each cost 50 s. Adding 100 **metres** to 50 **seconds** gives B priority 150, so the algorithm can prematurely accept C at 120. The valid estimate gives B priority 100 and finds the 100 s route.
