"""CPU ticket classifier. Only setup_model.py downloads model files.

Run local training on synthetic training rows. Never pass validation or test
rows to train(). Predict only after deciding which model to measure.
"""
import json
import os
from contextlib import nullcontext
from pathlib import Path

# This program uses public, hash-checked local files. Never load remote code.
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

import torch
from peft import LoraConfig, PeftModel, TaskType, get_peft_model
from safetensors.torch import load_file
from transformers import BertConfig, BertForSequenceClassification, BertTokenizerFast

from setup_model import MODEL_ID, REVISION, verify

SEED = 73
BATCH = 8
MAX_TOKENS = 64
MAX_ROWS = 64
RANKS = (2, 4, 8)
DEFAULT_LABELS = ("access", "network", "printing")


def _reset():
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    torch.manual_seed(SEED)


class TicketModel:
    """A new instance always starts from the same base and classifier head."""

    def __init__(self, labels=DEFAULT_LABELS, assets=None):
        self.labels = list(labels)
        if self.labels != list(DEFAULT_LABELS):
            raise ValueError("Label order must be access, network, printing.")
        root = verify(assets)
        _reset()
        self.tokenizer = BertTokenizerFast(vocab_file=str(root / "vocab.txt"), do_lower_case=True)
        config = BertConfig.from_json_file(str(root / "config.json"))
        config.id2label = dict(enumerate(self.labels))
        config.label2id = {label: i for i, label in enumerate(self.labels)}
        config._attn_implementation = "eager"
        self.model = BertForSequenceClassification(config)
        # Load exactly the BERT encoder and pooler. Pretraining heads for
        # predicting masked words and next sentences do not classify tickets.
        weights = load_file(str(root / "model.safetensors"), device="cpu")
        encoder = {key.removeprefix("bert."): value
                   for key, value in weights.items() if key.startswith("bert.")}
        self.model.bert.load_state_dict(encoder, strict=True)
        self.model.requires_grad_(False)
        self.model.eval()
        self.total = sum(p.numel() for p in self.model.parameters())
        self.adapted = False

    def _encode(self, texts):
        if not texts or len(texts) > BATCH:
            raise ValueError("Each batch must have 1 to 8 tickets.")
        if any(not isinstance(t, str) or not t.strip() or len(t) > 512 for t in texts):
            raise ValueError("Use a nonempty synthetic ticket up to 512 characters.")
        return self.tokenizer(texts, truncation=True, padding=True, max_length=MAX_TOKENS,
                              return_tensors="pt")

    def tokenize(self, text):
        """Return the actual input tokens including the two special markers."""
        ids = self._encode([text])["input_ids"][0].tolist()
        return self.tokenizer.convert_ids_to_tokens(ids)

    def predict(self, texts, disable=False):
        if isinstance(texts, str):
            raise ValueError("Pass a list of texts, even for one ticket.")
        texts = list(texts)
        if not 1 <= len(texts) <= MAX_ROWS:
            raise ValueError("Predict 1 to 64 tickets per call.")
        self.model.eval()
        bypass = self.model.disable_adapter() if self.adapted and disable else nullcontext()
        predictions = []
        with bypass, torch.no_grad():
            for start in range(0, len(texts), BATCH):
                batch = self._encode(texts[start:start + BATCH])
                logits = self.model(**batch).logits
                predictions.extend(self.labels[i] for i in logits.argmax(dim=1).tolist())
        return predictions

    def train(self, rows, rank=4, lr=0.005, epochs=6):
        """Adapt query/value projections and a copy of the classification head."""
        if self.adapted:
            raise ValueError("Start a fresh TicketModel for each experiment.")
        if type(rank) is not int or rank not in RANKS:
            raise ValueError("Rank must be 2, 4 or 8.")
        if type(epochs) is not int or not 1 <= epochs <= 12 or not 0.0001 <= lr <= 0.02:
            raise ValueError("Use 1 to 12 epochs and a learning rate from 0.0001 to 0.02.")
        rows = list(rows)
        if not 1 <= len(rows) <= MAX_ROWS:
            raise ValueError("Train on 1 to 64 approved training rows.")
        for row in rows:
            if row.get("split", "train") != "train":
                raise ValueError("Only training rows are allowed.")
            if row["label"] not in self.labels:
                raise ValueError("Unrecognized training label.")
            self._encode([row["text"]])

        _reset()
        config = LoraConfig(task_type=TaskType.SEQ_CLS, r=rank, lora_alpha=2 * rank,
                            target_modules=["query", "value"], modules_to_save=["classifier"],
                            lora_dropout=0.0, bias="none")
        self.model = get_peft_model(self.model, config)
        self.adapted = True
        trainable = {n: p for n, p in self.model.named_parameters() if p.requires_grad}
        low_rank = {n: p for n, p in trainable.items() if ".lora_" in n}
        before = {n: p.detach().clone() for n, p in low_rank.items()}
        total = sum(p.numel() for p in self.model.parameters())
        count = sum(p.numel() for p in trainable.values())
        lora = sum(p.numel() for p in low_rank.values())
        if lora != 1024 * rank or count - lora != 387:
            raise RuntimeError("Unexpected trainable parameters. Check pinned package versions.")

        optimizer = torch.optim.AdamW(trainable.values(), lr=lr, weight_decay=0.01)
        shuffle = torch.Generator().manual_seed(SEED)
        losses, steps = [], 0
        self.model.train()
        for _ in range(epochs):
            order = torch.randperm(len(rows), generator=shuffle).tolist()
            epoch_sum = 0.0
            for start in range(0, len(rows), BATCH):
                samples = [rows[i] for i in order[start:start + BATCH]]
                batch = self._encode([s["text"] for s in samples])
                targets = torch.tensor([self.labels.index(s["label"]) for s in samples])
                optimizer.zero_grad(set_to_none=True)
                loss = self.model(**batch, labels=targets).loss
                if not torch.isfinite(loss):
                    raise RuntimeError("Nonfinite loss. Restart from a fresh base with a smaller rate.")
                loss.backward()
                optimizer.step()
                steps += 1
                epoch_sum += loss.item() * len(samples)
            losses.append(round(epoch_sum / len(rows), 6))
        self.model.eval()
        changed = any(not torch.equal(before[n], p.detach()) for n, p in low_rank.items())
        if not changed:
            raise RuntimeError("No LoRA weights changed.")
        return dict(rank=rank, lr=lr, epochs=epochs, steps=steps, losses=losses, changed=changed,
                    trainable=count, total=total, lora=lora, head=count - lora, base=self.total)

    def _identity(self):
        return dict(model=MODEL_ID, revision=REVISION, labels=self.labels, seed=SEED)

    def save(self, path):
        if not self.adapted:
            raise ValueError("Train or load an adapter before saving.")
        folder = Path(path)
        self.model.save_pretrained(str(folder), safe_serialization=True, save_embedding_layers=False)
        (folder / "ticket.json").write_text(json.dumps(self._identity(), indent=2) + "\n",
                                            encoding="utf-8")

    def load(self, path):
        if self.adapted:
            raise ValueError("Reload into a fresh TicketModel.")
        folder = Path(path)
        if not all((folder / f).is_file() for f in
                   ("ticket.json", "adapter_config.json", "adapter_model.safetensors")):
            raise ValueError("Missing adapter files. Run training and save the result first.")
        if json.loads((folder / "ticket.json").read_text(encoding="utf-8")) != self._identity():
            raise ValueError("Wrong model revision, seed or label order. Regenerate this adapter.")
        self.model = PeftModel.from_pretrained(self.model, str(folder.resolve()),
                                               local_files_only=True, is_trainable=False)
        self.model.eval()
        self.adapted = True
        return self
