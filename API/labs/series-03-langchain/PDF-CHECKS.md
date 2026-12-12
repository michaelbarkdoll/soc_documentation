# Series 3 accessibility review

[Series guide](README.md) · [Test record](TESTING.md) · [Handout SHA-256 list](handout-checksums.sha256)

## Checks on December 12, 2026

Each row applies to one final five-page PDF. The Windows check copies have unique names to distinguish the labs. SHA-256 comparisons match those copies to the student files. Pass refers to a completed automated test. Clear means the panel reported no issues. Good to go summarizes Word’s “Looks good! No issues found.” and PowerPoint’s “Accessibility: Good to go” on the editable files in the same folder. Windows UI Automation read the results directly from PAC 2026 and Microsoft Office.

| Lab | PAC 2026 PDF/UA | PAC WCAG 2.2 | PAC Quality | PAC AI | veraPDF UA-1 | Word | PowerPoint | PDF SHA-256 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [01](01-connect/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `e581cc7cfae5991e883fea0877d5621c29f86f37b1ae0e5dc98de07e1aa2a2ea` |
| [02](02-messages/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `2a1bdf803071b8a55edeadded2b06eadf108031888f047f80142dc2d46e1cc2d` |
| [03](03-requests/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `0cf6814345578dc482a1a7334fcac5699dd6701b7e29082282c54941a166a879` |
| [04](04-tools/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `4efea713355ce616c1c934e614f166357710c3833c7086d375471bdd6848dcce` |
| [05](05-documents/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `c04f6ab4c5c98c7b76d9515c6081fa84714a9f5cbdff7570720e0a5e29b39f5d` |
| [06](06-search/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `27edaf8fb91d51d5c5381daad9ad5efbbc7c927d8be723e22368ca387fa7f85e` |
| [07](07-graph/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `cea73d972a2f2b58a8b1c3f74be9d98a94f5f6b97bf730badd3fabd622ab8382` |
| [08](08-routing/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `78767fbe3b64f1685ada1ac08b365910f1b2a681d839c24acb8defcf6fea3f55` |
| [09](09-memory/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `c951d2b6f2c0047b99c279f325efaf878067849a5f4699a37bf4f3996f00614c` |
| [10](10-approval/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `4fd741265ef888f2f1ef3cd53c0447ea7f8f5ba77ba236b5f8012bc56f310442` |
| [11](11-debug/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `1547ac20cd98664c6100feff61f6e1cbb2f8e4f60aad71bebb7461d9e60c22d3` |
| [12](12-capstone/handout.pdf) | Pass | Pass | Clear | Clear | Pass | Good to go | Good to go | `aa261b6ab04ddc5a23e44267223f0a3ddf76d11c563eb927f89741b5df732092` |

The source handouts use native headings and lists, two captioned figures per file with alternative text, descriptive links and a single reading column. We exported with Word’s structural tags, checked the PDF/UA structure and ran `verapdf --flavour ua1 --format text`. The rendered review covered all 60 pages. We inspected the sequence of headings, commands, text and images, link targets, contrast, screenshot readability and page breaks. The Lab 03 handout received a corrected pre-edit command followed by a new export and validation.

PAC’s initial AI review flagged two heading-like labels and a list in Lab 01. We changed the Word source to use headings for prerequisites and reference checks, created native lists for key terms and resources, and re-exported the handouts. A further list warning on Lab 07 led us to separate the graph edit into its own subsection. We checked that page’s reading order, re-exported the file and repeated the checks. The table records only results for the current files.

The 12 decks have 108 slides with speaker notes, native titles and editable text. We reviewed the rendered slides, order, font sizes, image descriptions and spacing. The online and offline guides give text explanations alongside the screenshots. Automated checks do not replace a learner’s review with a screen reader. Repeat the checks after any new export.
