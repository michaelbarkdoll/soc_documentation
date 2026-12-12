# Series 7 handout accessibility checks

[Series 7 directory](README.md) · [Lab test results](TESTING.md)

Each PDF was opened in PAC 2026 on Windows. The dates below refer to the exact exports identified by the SHA-256 values. A clear Quality or AI panel means PAC reported no issues in that panel. The independent veraPDF 1.30.2 run used the PDF/UA-1 profile.

| Handout | Pages | PAC date | PDF/UA | WCAG 2.2 | Quality | AI | veraPDF date | PDF/UA-1 |
| --- | ---: | --- | --- | --- | --- | --- | --- | --- |
| [01. Choose a customization strategy](01-baselines/handout.pdf) | 4 | 2026-12-12 | Pass | Pass | Clear | Clear | 2026-12-12 | Pass |
| [02. Keep related tickets together](02-split/handout.pdf) | 4 | 2026-12-12 | Pass | Pass | Clear | Clear | 2026-12-12 | Pass |
| [03. Review generated training tickets](03-augment/handout.pdf) | 4 | 2026-12-12 | Pass | Pass | Clear | Clear | 2026-12-12 | Pass |
| [04. Inspect tokens and a local baseline](04-tokenize/handout.pdf) | 4 | 2026-12-12 | Pass | Pass | Clear | Clear | 2026-12-12 | Pass |
| [05. Train a small LoRA adapter](05-train/handout.pdf) | 4 | 2026-12-12 | Pass | Pass | Clear | Clear | 2026-12-12 | Pass |
| [06. Select a rank on validation](06-select/handout.pdf) | 4 | 2026-12-12 | Pass | Pass | Clear | Clear | 2026-12-12 | Pass |
| [07. Reload and roll back an adapter](07-reload/handout.pdf) | 4 | 2026-12-12 | Pass | Pass | Clear | Clear | 2026-12-12 | Pass |
| [08. Publish a ticket classifier model card](08-capstone/handout.pdf) | 4 | 2026-12-12 | Pass | Pass | Clear | Clear | 2026-12-12 | Pass |

## File fingerprints

Run `Get-FileHash -Algorithm SHA256 .\handout.pdf` in PowerShell or `sha256sum handout.pdf` in Ubuntu from the numbered lab folder. Compare all 64 characters with the matching row.

| PDF | SHA-256 |
| --- | --- |
| `01-baselines/handout.pdf` | `de95b4439b1826dcabd874ceecd927e09db7e5bc8753cd95f4c6eb3832621f13` |
| `02-split/handout.pdf` | `f970a4be33aab074df6b65272a486e13477adc7329b42be45c075421ad45adc8` |
| `03-augment/handout.pdf` | `e1ca23e2f34a1fe99e1e71085f0c47df620e8aeca6dc2403488c8ebc41e2c50e` |
| `04-tokenize/handout.pdf` | `f1b1657e8ecdecce42e3badb16f4ab2e6b9096ef57a76be5bc5d014ee45c49f8` |
| `05-train/handout.pdf` | `7bd285d54a8838e3787b0ed01afaac059bd8d11cbe50443d02a08e1c38892b0b` |
| `06-select/handout.pdf` | `c84805554ef739f246074ccc2f6c27e74490cd263b5e69f97ef694de89088401` |
| `07-reload/handout.pdf` | `302bc5a8808313496c35e5131a24dbb4a03736db2acc782624fee2f4e9eeabe6` |
| `08-capstone/handout.pdf` | `5e142f49ed82008274d84279b4a7df007187825c29e6a296af977fe035116a38` |

## Corrections

On December 12, PAC’s AI panel identified a possible missing heading around the bold words “Common mistake” on page 4 of Lab 05. The original PDF had SHA-256 `f7957c4f53316e03843e98300997dc2ace295f0852e7d6665750897e3c59a69f`. The revised Word source integrates the warning and discussion prompt into ordinary sentences. The table shows the results for the new export only.

Lab 06 also drew one missing-structure warning in the AI panel. The original PDF had SHA-256 `acf805aed4a08f8010ad7f6ca4313766407515e68b1a1b750ec42f27037d975a`. Revising the page 4 lead-ins did not resolve it. PAC’s detailed preview for `a131b471989452899f20a8001d8bde1ce7866cd075106f55ff7b77c304939c67` highlighted the two adjacent setup commands on page 1 as a possible list. The final handout introduces each command with its own instruction. The revised files were exported from Word and reopened in both checkers.

## Scope

These results apply to the listed PDFs. After correcting a Word source, export the handout again and repeat both tools on that file. Automated checks cannot confirm that every reader can follow the lesson. Test the order of the instructions, links, and screenshot descriptions with assistive technology.
