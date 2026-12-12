"""Offline CPU integrity checks. Run python test_engine.py after SETUP.md."""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class EngineTests(unittest.TestCase):
    """Use only these three synthetic rows. No held-out rows or live calls."""

    rows = [
        {"text": "I cannot log in to my email.", "label": "access"},
        {"text": "Our network has no signal.", "label": "network"},
        {"text": "The printer has no toner.", "label": "printing"},
    ]

    @classmethod
    def setUpClass(cls):
        from engine import TicketModel
        cls.constructor = TicketModel

    def test_asset_verification(self):
        from setup_model import verify, valid
        self.assertTrue(valid(verify() / "vocab.txt", "vocab.txt"))
        with TemporaryDirectory() as tmp:
            bad_file = Path(tmp) / "config.json"
            bad_file.write_text("{}", encoding="utf-8")
            self.assertFalse(valid(bad_file, "config.json"))
            with self.assertRaisesRegex(ValueError, "Missing or changed"):
                self.constructor(assets=tmp)

    def test_model_contract(self):
        m = self.constructor()
        tokens = m.tokenize("print " * 80)
        self.assertEqual((len(tokens), tokens[0], tokens[-1]), (64, "[CLS]", "[SEP]"))
        with self.assertRaises(ValueError):
            self.constructor(labels=["printing", "network", "access"])
        for invalid in ([], [" "], ["x" * 513], ["ticket"] * 65, "ticket"):
            with self.subTest(invalid_type=type(invalid)), self.assertRaises(ValueError):
                m.predict(invalid)
        for options in (dict(rank=0), dict(lr=1), dict(epochs=13)):
            with self.subTest(options=options), self.assertRaises(ValueError):
                m.train(self.rows, **options)
        for split in ("test", "validation"):
            with self.assertRaises(ValueError):
                m.train([dict(self.rows[0], split=split)])
        with self.assertRaises(ValueError):
            m.train([dict(self.rows[0], label="unknown")])

    def test_update_rollback_and_identity(self):
        import torch

        m = self.constructor()
        originals = [(p, p.detach().clone()) for p in m.model.parameters()]
        texts = [r["text"] for r in self.rows]
        base = m.predict(texts)
        stats = m.train(self.rows, rank=4, epochs=2)
        self.assertEqual((stats["steps"], stats["lora"], stats["head"]), (2, 4096, 387))
        self.assertTrue(stats["changed"])
        self.assertEqual(stats["total"] - stats["trainable"], stats["base"])
        self.assertTrue(all(not p.requires_grad and torch.equal(p, old) for p, old in originals))
        self.assertTrue(any(p.count_nonzero().item() for n, p in m.model.named_parameters()
                            if ".lora_B." in n))
        trained = m.predict(texts)
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            with self.assertRaises(ValueError):
                self.constructor().load(folder)
            m.save(folder)
            self.assertTrue((folder / "adapter_model.safetensors").is_file())
            self.assertFalse((folder / "model.safetensors").exists())
            again = self.constructor().load(folder)
            reloaded = dict(again.model.named_parameters())
            for name, p in m.model.named_parameters():
                self.assertTrue(torch.equal(p, reloaded[name]), name)
            self.assertEqual(again.predict(texts), trained)
            self.assertEqual(again.predict(texts, disable=True), base)
            self.assertEqual(again.predict(texts), trained)
            meta = folder / "ticket.json"
            bad = json.loads(meta.read_text(encoding="utf-8"))
            bad["seed"] = 123
            meta.write_text(json.dumps(bad), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Wrong model revision"):
                self.constructor().load(folder)


def check_engine():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(EngineTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful() or result.skipped:
        raise AssertionError("Engine integrity checks incomplete.")
    return result.testsRun


if __name__ == "__main__":
    check_engine()
