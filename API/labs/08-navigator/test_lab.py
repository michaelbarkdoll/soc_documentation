"""Use Floyd-Warshall as an independent shortest-path oracle on this tiny map."""

import json
import math
import unittest

import lab


def oracle(graph):
    table = {(a, b): (0 if a == b else graph[a].get(b, math.inf))
             for a in graph for b in graph}
    for via in graph:
        for a in graph:
            for b in graph:
                table[a, b] = min(table[a, b], table[a, via] + table[via, b])
    return table


class Gateway:
    def __init__(self, value):
        self.value = value

    def chat(self, prompt, **options):
        return self.value


class Navigation(unittest.TestCase):
    def test_all_routes(self):
        checks = 0
        for step_free in [False, True]:
            for avoid in [None, *lab.NODES]:
                graph = lab.build_graph({"step_free": step_free, "avoid": avoid})
                reference = oracle(graph)
                for a in graph:
                    for b in graph:
                        for heuristic in (False, True):
                            route = lab.shortest(graph, a, b, heuristic)
                            cost = reference[a, b]
                            self.assertEqual(route["Distance (m)"], cost if math.isfinite(cost) else None)
                            path = route["Path"]
                            if math.isfinite(cost):
                                self.assertEqual((path[0], path[-1]), (a, b))
                                self.assertNotIn(avoid, path)
                                self.assertEqual(sum(graph[u][v] for u, v in zip(path, path[1:])), cost)
                                if step_free:
                                    self.assertTrue(all({a, b} != {"Quad", "Studio"}
                                                        for a, b in zip(path, path[1:])))
                            checks += 1
        self.assertEqual(checks, 2628)

    def test_examples(self):
        for text, distance in zip([lab.DEFAULT, *lab.PROMPTS], [628, 520, 658, 520, 628]):
            result = lab.run(None, text)
            self.assertEqual(result["Distance (m)"], distance)
            json.dumps(result, allow_nan=False)

    def test_once_avoided(self):
        out = lab.run(None, "From Gate to Library without stairs and avoid Union")
        self.assertEqual(out["Map"]["path"], ["Gate", "Garden", "Cafe", "Library"])
        self.assertNotIn("Union", out["Map"]["nodes"])
        self.assertEqual([leg["Metres"] for leg in out["Legs"]], [184, 290, 184])

    def test_unreachable(self):
        graph = {"Gate": {}, "Library": {}}
        for heuristic in (False, True):
            result = lab.shortest(graph, "Gate", "Library", heuristic)
            self.assertIsNone(result["Distance (m)"])
            self.assertEqual(result["Path"], [])

    def test_zero_cost(self):
        result = lab.run(None, "From Quad to Quad")
        self.assertEqual(result["Distance (m)"], 0)
        self.assertEqual(result["Map"]["path"], ["Quad"])
        self.assertEqual(result["Legs"], [])

    def test_offline_normalization(self):
        plan = lab.parse_local("  FROM Gate   To HALL without STAIRS.")
        self.assertEqual(plan, {"start": "Gate", "end": "Hall", "step_free": True, "avoid": None})

    def test_no_implicit_guessing(self):
        for prompt in ["From Gate to Moon", "To Library", "From Gate to Hall avoid Gate", ""]:
            with self.assertRaises(ValueError):
                lab.run(None, prompt)

    def test_valid_model_plan(self):
        plan = json.dumps(lab.parse_local(lab.DEFAULT))
        result = lab.run(Gateway(plan), "Get me from Gate to Library with no steps.")
        self.assertTrue(result["Interpretation"]["step_free"])
        self.assertEqual(result["Distance (m)"], 628)

    def test_model_cannot_silently_drop_exact_request(self):
        plan = dict(lab.parse_local(lab.DEFAULT), step_free=False)
        with self.assertRaises(ValueError):
            lab.run(Gateway(json.dumps(plan)), lab.DEFAULT)

    def test_invalid_interpretation(self):
        original = lab.parse_local(lab.DEFAULT)
        for edits in ({"avoid": "Gate"}, {"step_free": "false"}, {"start": "Airport"},
                      {"end": []}, {"distance": 1}, {"avoid": ""}):
            with self.assertRaises(ValueError):
                lab.run(Gateway(json.dumps(dict(original, **edits))), "A custom trip")

    def test_malformed_response(self):
        for raw in ["[]", "Go directly.", "{}", "null"]:
            with self.assertRaises(ValueError):
                lab.run(Gateway(raw), lab.DEFAULT)

    def test_heuristic_condition(self):
        graph = lab.build_graph(lab.parse_local("From Gate to Hall"))
        for a, edges in graph.items():
            for b, length in edges.items():
                self.assertGreaterEqual(length, math.dist(lab.NODES[a], lab.NODES[b]))
                self.assertEqual(graph[b][a], length)


if __name__ == "__main__":
    unittest.main()
