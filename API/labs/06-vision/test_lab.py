"""Check the screenshot path, label alignment and gateway boundaries offline."""

import json
import unittest

import lab


class Gateway:
    def __init__(self, response):
        self.calls = []
        self.response = response

    def chat(self, prompt, **options):
        self.calls.append((prompt, options))
        if "image" in options:
            return self.response
        return "A draft is unsaved. Buttons, left to right, are Cancel and Save."


class Vision(unittest.TestCase):
    def test_read_reference(self):
        ref, image = lab.load_example()
        self.assertEqual((ref["width"], ref["height"]), (720, 316))
        self.assertEqual(image[:4], b"\x89PNG")
        self.assertEqual(ref["buttons"], ["Cancel", "Save"])

    def test_all_presets_serialize(self):
        for sample in [lab.DEFAULT, *lab.PROMPTS]:
            result = lab.run(None, sample)
            json.dumps(result, allow_nan=False)
            self.assertEqual(result["Reference buttons"], ["Cancel", "Save"])

    def test_order_matters_even_with_full_recall(self):
        scores = lab.run(None, "compare Save, Cancel")["Scores"]
        self.assertEqual(scores["F1"], 1)
        self.assertFalse(scores["Exact order"])

    def test_repeated_label(self):
        scores = lab.run(None, "compare Save, Save")["Scores"]
        self.assertEqual(scores["Extra"], ["save"])
        self.assertEqual(scores["Missing"], ["cancel"])
        self.assertEqual(scores["F1"], .5)

    def test_no_predictions(self):
        observation = dict(lab.BASELINE, buttons=[])
        scores = lab.measure(observation, lab.BASELINE)
        self.assertEqual(scores["Button precision"], 0)
        self.assertEqual(scores["Button recall"], 0)
        self.assertEqual(scores["F1"], 0)

    def test_extra_label(self):
        scores = lab.run(None, "compare Cancel, Save, Help")["Scores"]
        self.assertEqual(scores["Button precision"], .667)
        self.assertEqual(scores["Button recall"], 1)
        self.assertEqual(scores["F1"], .8)

    def test_normalization(self):
        self.assertEqual(lab.normalize("  SaVe  "), "save")
        self.assertEqual(lab.normalize("Save    changes?"), "save changes?")
        self.assertTrue(lab.run(None, "compare   CANCEL, sAvE ")["Scores"]["Exact order"])

    def test_compare_bypasses_gateway(self):
        api = Gateway("")
        lab.run(api, "compare Save")
        self.assertEqual(api.calls, [])

    def test_image_only_in_first_call(self):
        api = Gateway(json.dumps(lab.BASELINE))
        result = lab.run(api, "audit")
        self.assertTrue(result["Scores"]["Exact order"])
        self.assertEqual(len(api.calls), 2)
        first, second = api.calls
        self.assertTrue(first[1]["image"].startswith(b"\x89PNG"))
        self.assertEqual(first[1]["model"], "Holo4-27B")
        self.assertNotIn("Cancel", first[0])
        self.assertNotIn("image", second[1])
        self.assertIn("Cancel", second[0])
        self.assertEqual(result["Reference labels missing from draft"], [])

    def test_fenced_json(self):
        api = Gateway("```json\n" + json.dumps(lab.BASELINE) + "\n```")
        lab.run(api, "alt")
        self.assertIn("alternative text", api.calls[1][0])

    def test_invalid_output_never_reaches_writer(self):
        for raw in ["{}", "not JSON", "null", "[]", json.dumps(dict(lab.BASELINE, buttons="Save"))]:
            api = Gateway(raw)
            with self.assertRaises(ValueError):
                lab.run(api, "audit")
            self.assertEqual(len(api.calls), 1)

    def test_reject_file_paths_and_empty_labels(self):
        for sample in ["", "audit ../other.png", "compare", "compare Save,", "alt /photo"]:
            with self.assertRaises(ValueError):
                lab.run(None, sample)


if __name__ == "__main__":
    unittest.main()
