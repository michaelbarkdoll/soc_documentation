# Series 5 accessibility check record

[Series guide](README.md) · [Test results](TESTING.md)

**Review date — December 12, 2026.** Match the full SHA-256 before using a result. Each lab has a four-page student handout and an eight-slide presentation. The filenames used in the desktop checks include the lab number to distinguish open windows. Their bytes match the files listed below.

## PDF results

The PAC columns refer to PAC 2026 on Windows. The last column is a separate PDF/UA-1 validation with veraPDF 1.30.2. An unconfirmed result remains pending. A machine check cannot establish that instructions are understandable to every reader.

| Lab and PDF | Date | Tags | PAC PDF/UA | PAC WCAG 2.2 | Quality | AI | veraPDF |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| [01](01-baseline/handout.pdf) | 2026-12-12 | 109 | Pass | Pass | Clear | Clear | Pass |
| [02](02-labels/handout.pdf) | 2026-12-12 | 109 | Pass | Pass | Clear | Clear | Pass |
| [03](03-routing/handout.pdf) | 2026-12-12 | 109 | Pass | Pass | Clear | Clear | Pass |
| [04](04-retrieval/handout.pdf) | 2026-12-12 | 109 | Pass | Pass | Clear | Clear | Pass |
| [05](05-grounding/handout.pdf) | 2026-12-12 | 109 | Pass | Pass | Clear | Clear | Pass |
| [06](06-judge/handout.pdf) | 2026-12-12 | 109 | Pass | Pass | Clear | Clear | Pass |
| [07](07-trials/handout.pdf) | 2026-12-12 | 109 | Pass | Pass | Clear | Clear | Pass |
| [08](08-tracking/handout.pdf) | 2026-12-12 | 112 | Pass | Pass | Clear | Clear | Pass |
| [09](09-gate/handout.pdf) | 2026-12-12 | 109 | Pass | Pass | Clear | Clear | Pass |
| [10](10-capstone/handout.pdf) | 2026-12-12 | 109 | Pass | Pass | Clear | Clear | Pass |

## Office checker

The two columns report the desktop Office Accessibility Checker separately from structural and visual checks.

| Lab | Word | PowerPoint |
| --- | --- | --- |
| 01 | Good to go | Good to go |
| 02 | Good to go | Good to go |
| 03 | Good to go | Good to go |
| 04 | Good to go | Good to go |
| 05 | Good to go | Good to go |
| 06 | Good to go | Good to go |
| 07 | Good to go | Good to go |
| 08 | Good to go | Good to go |
| 09 | Good to go | Good to go |
| 10 | Good to go | Good to go |

## What was inspected

PAC flagged ten apparent untagged headings in the first Lab 01 export. The review identified an inline definition label. The revised Word files use regular text for definitions and a native list with one command per item. A link completeness warning on Lab 08 led to another export. The handout now directs students to open the local address printed by their own running viewer. Only results for the matching revised PDF appear above.

- **Handouts.** One top-level heading introduces each document. Second-level headings, native lists and inline figures follow the order in which students perform the work. Each report has alternative text and a caption. The prose also gives the significant values. Text links identify their destinations. Handouts have no layout tables.
- **PDFs.** Exported from Word with document structure tags, then checked the PDF/UA identifier, title, language, tagged structure, links, figure descriptions and text placement. Reviewed all 40 rendered pages for clipping, whitespace, contrast, order and legibility. The original and changed reports use separate figures. Lab 08 was exported again after the MLflow navigation instructions changed.
- **Slides.** Reviewed 80 rendered slides, including native titles, reading sequence, accessible table headers, notes, alternative descriptions for both report images per lab, contrast and alignment. The numerical results are also explained in text. Screenshots capture the supplied practice reports.
- **Recheck after changes.** Edit the source, export again and repeat the affected checks. In PAC 2026, open each final PDF and inspect all four result groups. For the second validator run `verapdf --format text --flavour ua1 01-baseline/handout.pdf`, substituting each lab folder. Use `Get-FileHash .\01-baseline\handout.pdf -Algorithm SHA256` on Windows or `sha256sum 01-baseline/handout.pdf` on Linux.

## File identities

| File | SHA-256 |
| --- | --- |
| [01-baseline/handout.pdf](01-baseline/handout.pdf) | `6298d7a4b2bd9b3a98a7bd072853e1417575edabe83f37245d7928edcd547e82` |
| [01-baseline/handout.docx](01-baseline/handout.docx) | `3d0132754cbdb0f30932e5aad193e4e4767de7c1321ff3bc79a8301a4d92541b` |
| [01-baseline/instructor.pptx](01-baseline/instructor.pptx) | `8247a8e7b80b403a89a85c71ca98a5606b3f89e13ba0116bdfc583a02c030798` |
| [02-labels/handout.pdf](02-labels/handout.pdf) | `fbe3ac94960f0e1859c60036a64c634a46f9e2d02b13c2e89c768e1b6126e0dd` |
| [02-labels/handout.docx](02-labels/handout.docx) | `2a0702982d5e6431579a2bda44931baf220e96e2eb01fdd63c6196e362aa062f` |
| [02-labels/instructor.pptx](02-labels/instructor.pptx) | `07e6c374596c896a6d31c097a7fb67619af9eeae97ed56550b92d7c1163ce83f` |
| [03-routing/handout.pdf](03-routing/handout.pdf) | `9aef90758961ab4c27a4fbc7ef96de5bfc5fc1817e686414a9860eb24844220a` |
| [03-routing/handout.docx](03-routing/handout.docx) | `93ff04fafc6477c4d1d017edfa684167438e99956a5fd377f288dfc12038d099` |
| [03-routing/instructor.pptx](03-routing/instructor.pptx) | `42989afb6ad3d5f190e4ce9322179e48cd20e82acf200f444bb07da2fc0e36cd` |
| [04-retrieval/handout.pdf](04-retrieval/handout.pdf) | `838a28cefdec14e33f4414e6d63e0cf0fb13a1ae3348f6f9665d8bb289dd8390` |
| [04-retrieval/handout.docx](04-retrieval/handout.docx) | `d30aeda2ad88fa4a155acf20f5e4bbe84a76fbb200357e81ada4f1c23651826b` |
| [04-retrieval/instructor.pptx](04-retrieval/instructor.pptx) | `95a410a61e2804946bcf681c6cfb86ffaaa9b64b511a2d29d7d94d8575d09429` |
| [05-grounding/handout.pdf](05-grounding/handout.pdf) | `6a9b82fd0815641d84809d0bcaafcad5c1144758699114a2b27111becf483c43` |
| [05-grounding/handout.docx](05-grounding/handout.docx) | `a26cee5f3e48d32951f1eeaf852169c65e158b329094c9b927a07a3878348ccd` |
| [05-grounding/instructor.pptx](05-grounding/instructor.pptx) | `0f21576f3da7dcc3d52879ce3a228511e2675c57c9bebc9a9555e8287c8a3a65` |
| [06-judge/handout.pdf](06-judge/handout.pdf) | `dab5e4e9cc4eefa7dca6b6f43a073ca507695342e208739c34a1973c38f3160b` |
| [06-judge/handout.docx](06-judge/handout.docx) | `865a23b57107c108b1f9ac469698bdc1541a2f65be6cc3dbffa66865f40090f6` |
| [06-judge/instructor.pptx](06-judge/instructor.pptx) | `459cc70f51de5ec7b183f05c1f1854dbedacdcf32c028228bf8a8130947cd61a` |
| [07-trials/handout.pdf](07-trials/handout.pdf) | `705a0ff438853efdded91f3bf88573aa1948a729b2545e6c3b93a294a478c5e8` |
| [07-trials/handout.docx](07-trials/handout.docx) | `516f113b9382c05df61cc275ec1729e1d37934a7d7f6fb2022534acbd5142130` |
| [07-trials/instructor.pptx](07-trials/instructor.pptx) | `56f34adf0b926828ad174d24c9353f7833cb23dee87dd6f4e2ded07aa14dab63` |
| [08-tracking/handout.pdf](08-tracking/handout.pdf) | `ae12a6062e0c33409c590dc4f3bbc62ddceedfa7ecfaab49cf64adb7016b1a2e` |
| [08-tracking/handout.docx](08-tracking/handout.docx) | `97717ed17182aa493d5c2e75b092c1b14f94c90d12060dabb4190e32507d30e0` |
| [08-tracking/instructor.pptx](08-tracking/instructor.pptx) | `78b614b23d1eac91ef345256b4e67e8f35844b4d16c0f0c5a257f64ae4d10685` |
| [09-gate/handout.pdf](09-gate/handout.pdf) | `a0d476742e1b4a34c59ff7905711761bd4b7e768a27786336652e487d185c894` |
| [09-gate/handout.docx](09-gate/handout.docx) | `58959050fa515556ab28af83abdb811c7a1610b1f63f12f57b65a87657b77e64` |
| [09-gate/instructor.pptx](09-gate/instructor.pptx) | `a337a06faf6a29d453240a863bef286959d74ecd86cef13bbb96bc3919442eb4` |
| [10-capstone/handout.pdf](10-capstone/handout.pdf) | `7a70be6a668a467d0bdafd87c006da4ca26ac25240d6b42918ce9e4d36eb8c76` |
| [10-capstone/handout.docx](10-capstone/handout.docx) | `96f2c95db1bc4ef5eeff72f8b948debb07e946b54d4897d895d7b16d80e26fd1` |
| [10-capstone/instructor.pptx](10-capstone/instructor.pptx) | `be2a1a1ae6ca8eb71668ca93759b93fc7830415aa831ab1150046b83a70b5718` |
