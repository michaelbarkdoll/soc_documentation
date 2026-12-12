# Lab 08. Campus navigator

[All labs](../README.md) | [Source and map data](lab.py) | [Tests](test_lab.py) | [Qwen4 guide](../../model-guides/qwen4-35b-a3b-128k.md)

[Illustrated walkthrough](walkthrough.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf) · [Instructor slides with notes](instructor.pptx) · [Test results](../TESTING.md)

## Overview

**Time** 8–12 hours · **Level** Intermediate · **Prerequisites** Weighted graphs, priority queues, Python dictionaries and basic geometry

A student wants to walk from Gate to Library without stairs. Later, Union closes. Translate each request into graph constraints and compare Dijkstra's algorithm with A* on the same map.

**This map is fictional.** The example tracks a stairs flag and one optional closure. Real accessibility decisions also require verified information about surfaces, slopes, entrances and other conditions. Do not use the example for actual directions.

## Learning objectives

- Separate natural-language interpretation from shortest-path computation.
- Apply route constraints before searching and validate every returned leg.
- Compare explored nodes and shortest-path costs, then justify an admissible heuristic.

## Setup

Run one line at a time. The web server stays open until you press Ctrl+C. Reserve the last command in each block for the optional live phase.

1. Download the full `API/labs` directory. From the repository root run `cd API/labs`. Use Python 3.10 or newer. No additional packages are required.
2. Start with the offline example and tests. Launch `--web` to inspect the route diagram. Open the address printed in the terminal and stop the server with Ctrl+C.
3. For free-form requests, connect to campus or the [SIU VPN](https://oitkb.siu.edu/knowledge-base/siu-vpn-guide/). The last command makes one Qwen4 request. Enter your personal key at the hidden prompt or use an existing `SIU_AI_KEY` variable. Use only fictional place names.

**Windows PowerShell**

```powershell
py -3 run.py 08
py -3 run.py 08 --test
py -3 run.py 08 --web
py -3 run.py 08 --live
```

**macOS or Linux**

```bash
python3 run.py 08
python3 run.py 08 --test
python3 run.py 08 --web
python3 run.py 08 --live
```

## Walkthrough

1. **Sketch the map.** Locate `NODES` and `ROADS` in [lab.py](lab.py). The middle row runs from Gate through Hall, Quad and Studio to Library. Union and Museum form the northern route. Garden and Cafe form the southern route. The legs are undirected. Coordinates are in metres.
2. **Run a baseline.** Append `--text "From Gate to Library"` to the offline command. The middle route uses four 130 m legs. Identify the stair edge between Quad and Studio.
3. **Filter first.** Run the default example. In `Interpretation` verify that `step_free` is true. Inspect `build_graph`. It removes both directions of the stair edge before either search starts. The chosen route now travels through Union and Museum.
4. **Verify the arithmetic.** Each outer diagonal spans 130 m horizontally and 130 m vertically. Its length rounds up to 184 m. Adding the 260 m middle leg gives `184 + 260 + 184 = 628` m. Compare this with `Legs` and the two reported distances.
5. **Inspect the search trace.** Dijkstra prioritizes accumulated cost. A* adds a lower bound on the remaining distance. Here every edge costs at least its straight-line length. The triangle inequality makes the straight-line distance to the goal a lower bound. Rounding that estimate down preserves the bound.
6. **Check interpretation separately.** Try `--live --text "Please take me from Gate to Library with no steps and skip Union."` Inspect all four extracted fields before trusting the route. Python validates place names and field types. For the exact offline grammar it also checks that the model kept every explicit restriction.

## Experiments

In offline mode use `From START to END`, then optionally `without stairs` and `avoid PLACE`. For both restrictions join them with `and`. Enter a sample in the web interface or use `--text` in a terminal.

| Input | Expected distance | What changed |
| --- | ---: | --- |
| `From Gate to Library` | 520 m | The direct corridor is open. |
| `From Gate to Library without stairs` | 628 m | The route travels through Union and Museum. |
| `From Gate to Library without stairs and avoid Union` | 658 m | The southern path includes a 30 m detour. |
| `From Hall to Studio avoid Quad` | 520 m | The middle connection is closed. |
| `From Quad to Quad` | 0 m | Start and destination coincide. |

**Experiment A — Search effort.** For each row record path, cost, expansion count and visit order for both algorithms. The original default expands nine nodes with Dijkstra and seven with A*. Explain why different paths can still be equally short. A* need not expand fewer nodes in every case.

**Experiment B — Catch dropped constraints.** Write three paraphrases of the same fictional trip. Record the expected fields before making a live request. Score the interpretation independently of the computed distance. Describe one route that is optimal for the wrong interpretation.

**Build requirement.** Extend `build_graph` to support an additional closed edge. Keep the original cases unchanged by default. Reject closures outside the graph. Write tests for both directions, a valid alternate route and an unreachable destination. Isolate Library by removing all incident edges in a separate test fixture. Return an empty path and an absent distance for an unreachable destination.

## Check your work

- A valid route starts and ends at the requested vertices. Each adjacent pair is an available edge and the leg sum equals the reported cost.
- The stairs-free trip with Union closed visits Gate, Garden, Cafe and Library. No unavailable edge appears in the path.
- The tests compare both searches against an independent Floyd–Warshall implementation over 2,628 combinations of algorithm, origin, destination and constraints. Compare your edited graph with that oracle too.
- If the estimator exceeds the true remaining cost, recheck the guarantee that A* can safely stop when it first removes the goal from the queue.

## Deliverables

Submit the graph change, regression tests, the five-route comparison and your paraphrase results. Include a lower-bound argument, one manually verified path and a short explanation of an unreachable destination.

## Rubric

| Criterion | Points |
| --- | ---: |
| Correct constraint interpretation and validation | 20 |
| Route costs, leg checks and search comparison | 25 |
| Additional closure feature and regression tests | 30 |
| Heuristic argument and evidence-based analysis | 25 |

## Extension

Replace distance with travel time. Assign a maximum possible speed to the entire graph. Justify a time-based lower bound, and show with a counterexample why using metres directly in a queue ordered by seconds can give a misleading result.

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| Offline phrasing rejected | Use the exact grammar above and the listed place names, including `Cafe`. |
| Invalid or contradictory constraints | Check whether the excluded location is an endpoint or whether a restriction was omitted. |
| Distances differ between algorithms | Check edge weights, units and the bound used by A*. |
| No available route | Inspect the filtered graph. Keep every requested restriction when reporting failure. |

[Gateway troubleshooting](../../README.md#16-troubleshooting)
