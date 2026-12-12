# Series 2 handout checks

[Series guide](README.md) · [Platform tests](TESTING.md)

The SHA-256 in each row identifies the exact four-page PDF. Use `Get-FileHash .\handout.pdf -Algorithm SHA256` in Windows PowerShell or `sha256sum handout.pdf` in Ubuntu. A changed byte requires fresh checks.

## Windows checks on December 12, 2026

Each handout was exported from its Word source with document tags. The PDF/UA tagging pass preserved the heading hierarchy and figure descriptions. The review included all 40 rendered pages, page boundaries, captions, the order of instructions and the presence of the alternate text and guide links. The diagrams include a text explanation of the path and a link to the full screenshot.

The table separates the PAC 2026 PDF/UA and WCAG 2.2 results from the Quality and AI checks. The last check is veraPDF 1.30.2 with `--flavour ua1 --format text`. An automated pass does not guarantee that every reader will find a handout usable. Pending checks do not count as passes.

| Handout | Date | PAC PDF/UA | PAC WCAG 2.2 | Quality | AI | veraPDF PDF/UA-1 | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Lab 01](01-models/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `b4e66408951b0e3dd57f7633d483bd01f7d32c78c26ae03b57f734ec43e5ca4b` |
| [Lab 02](02-chat/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `3fb3103bf46c63329e838ece3fc069e8f34b86fc6bc7ea1b9ff721ba0da1ea68` |
| [Lab 03](03-csv/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `01faa10b2a52d64de114ccef5ffb8bab3d98d7d6654b2e482358228cbb01bc3e` |
| [Lab 04](04-validate/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `9aed3af0634f521f27ab32f0300c65b44b37b798dfdd2ef48346a62c3bd5d3a0` |
| [Lab 05](05-route/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `5481a09fb5c6e6cfc3db0e026fee1345ba31f94567f8ba2f34d9307b1f6b27b5` |
| [Lab 06](06-retry/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `7790b6d08e8051aa93203912d3091781602a0efe6f174beefab7a5bb4f98b0df` |
| [Lab 07](07-faq/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `e6983bf938a446627d32a1b87eb272ccd91f5ee7449ea8a6eaf3810ed2fa78e7` |
| [Lab 08](08-review/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `0632df17c2c12651344379158bba0512e00538a7dd5c286cb652c50e0cb3a270` |
| [Lab 09](09-weekly/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `71811cb34888feef96e8f9b56be38bc7a29f6d9e218be86707830898d7c63ad3` |
| [Lab 10](10-replay/handout.pdf) | 2026-12-12 | Pass | Pass | Clear | Clear | Pass | `29947e5d88ca189dfabc84cffff6163dee6a7fc6350ced548bf166c688fdfc5f` |

## Editable materials

The DOCX handouts use native headings, lists and links. The PowerPoint decks have ten slides apiece with speaker notes. Each linked screenshot has a text equivalent. Visual review covered 40 handout pages and 100 slides. The two example screens on each handout also appear in the illustrated walkthrough.

On December 12, 2026, the native Accessibility Assistant in Word and PowerPoint 16.0 build 20625 reported zero findings for each of the files below. These were complete-document and complete-deck checks. Each review copy was checked against the source before and after inspection. The Word sources were exported again after correcting link structure, run-in labels and isolated list items. PAC 2026 version 26.1.0.0 checked the resulting PDF copies on Windows. Their hashes matched the handouts in the lab folders.

| Lab | Word findings | PowerPoint findings | DOCX SHA-256 | PPTX SHA-256 |
| --- | --- | --- | --- | --- |
| 01 | 0 | 0 | `cd7cd2050678414df42393cff2ba63e782cf4a090d99bd4526f265a8de9dcf53` | `cb8d3ceac1eb5e45a0af0d7fa82b548f455e79573d63fcee223a63950187001a` |
| 02 | 0 | 0 | `f3cfca00c047cbf4e9680a408ee8012ddc4c1892ca941f46cb1edb8e57643c76` | `b102cd23e76571c30b5d9871dc84e2fabbb4b855848cc5e43324d7b1d658526f` |
| 03 | 0 | 0 | `008ebbe8699f00c53644a8d2bb853997ce7eabd34c9f4048cafca5494ad9d4fc` | `2c12c1337b50d28b6851fb420d98e167625af6b266e79614731f7a15d74dcf4e` |
| 04 | 0 | 0 | `f17070c41511cb90b099fa68c022acd850c21c32e3c0ffa013d9eee55bb786b2` | `0614a93a3954b120623da3fb3979652c13ba89d9c863bb8c2197f7d40c33b356` |
| 05 | 0 | 0 | `1030ea8aa9fd3af3f9128c24776d402f12a6e5d5d83077972f56115491f5e999` | `61b8f30d112c4c6f2bc545bfebd3745cd8fe87e51ca091e2480dff301f146fb4` |
| 06 | 0 | 0 | `37fe717946c002aa28dca6bbb61477734484245809d2fc62ae635d8520629e0f` | `d29f041487dd3f9023a7824b15949e0e393bee26ac53554203e44db412302158` |
| 07 | 0 | 0 | `92936caca608a854b53b2488ce9374fdd24a3343e9e69bd6f08c374e5f2644e1` | `ccefbaeb1b1d6cac4486706a2c8b4892c775c2461e645dce43db8b41d06eb7d6` |
| 08 | 0 | 0 | `1ff9c1629a234fb60e34e5e6e7a347c81e3bf595e98993108d1fd38241c5f95d` | `3d894f92f9a648cc608339f25c0754ad4c1ba5fc25d5e5e7cbfb75e869061ad4` |
| 09 | 0 | 0 | `174d740b6d4b9246650afe3e3818e9a06b7f5ce7b8d06c2f1a92e4c8fc286c51` | `877bdf9e425bba858179a58025e2f35c47bf54221be1bfa2575965bb6f10251b` |
| 10 | 0 | 0 | `9eead477be081c49d91d6ef7bcd686580dbbfdd17370d7ad25ab6dce0ac92e5d` | `ab0f6df1baef6a0bb3476de80ac69437d6f2fad73766b1d827dcd2fd0c031062` |