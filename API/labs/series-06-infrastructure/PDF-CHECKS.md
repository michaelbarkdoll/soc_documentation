# Series 6 accessibility checks

[Series guide](README.md) · [Test results](TESTING.md)

## Windows review on December 12, 2026

Each row identifies the PDF by its full SHA-256 below. The review copies have lab-specific filenames and match the file hashes recorded here. The Word and PowerPoint columns refer to the editable files in the same lab directory.

| PDF | Pages | PDF/UA | WCAG 2.2 | Quality | AI | Word | PowerPoint |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [01](01-trace/handout.pdf) | 4 | Pass | Pass | Clear | Clear | Pass | Pass |
| [02](02-client/handout.pdf) | 5 | Pass | Pass | Clear | Clear | Pass | Pass |
| [03](03-proxy/handout.pdf) | 5 | Pass | Pass | Clear | Clear | Pass | Pass |
| [04](04-vllm/handout.pdf) | 5 | Pass | Pass | Clear | Clear | Pass | Pass |
| [05](05-routing/handout.pdf) | 5 | Pass | Pass | Clear | Clear | Pass | Pass |
| [06](06-queue/handout.pdf) | 4 | Pass | Pass | Clear | Clear | Pass | Pass |
| [07](07-limits/handout.pdf) | 4 | Pass | Pass | Clear | Clear | Pass | Pass |
| [08](08-dashboard/handout.pdf) | 5 | Pass | Pass | Clear | Clear | Pass | Pass |
| [09](09-deploy/handout.pdf) | 5 | Pass | Pass | Clear | Clear | Pass | Pass |
| [10](10-rollback/handout.pdf) | 5 | Pass | Pass | Clear | Clear | Pass | Pass |

The four PDF columns report PAC 2026 results. Quality and AI are separate from the PDF/UA and WCAG 2.2 checks. Word and PowerPoint use the Microsoft Accessibility Checker. Automated checks cannot establish usability for every reader.

## veraPDF and file identities

veraPDF 1.30.2 checked the tagged PDFs against PDF/UA-1 on December 12, 2026. Each passing report recorded zero failed rules and zero failed checks. The links below point to the files that were checked. A change to any PDF requires new PAC and veraPDF checks.

### Lab 01. Trace a Qwen4 request

veraPDF passed 106 rules and 11961 checks.

- [Tagged PDF](01-trace/handout.pdf) · SHA-256 `46ff01c62f918e8ef4556bfe4c12d14e7af6b28ba512bab4bca88068a03878a7`
- [Editable Word handout](01-trace/handout.docx) · SHA-256 `2eb46c463d7f77ad15fc27f9b6280dca885910cd8e1fc1f696abf1bd6f2567fa`
- [PowerPoint with speaker notes](01-trace/instructor.pptx) · SHA-256 `5b554cb4bb275a4c8304ddb78dc6bd5a6a45373c954cd05d7d608e3e942b645c`

### Lab 02. Package a non-root client

veraPDF passed 106 rules and 15547 checks.

- [Tagged PDF](02-client/handout.pdf) · SHA-256 `a25ed9202954891ce45ba7a4a151fe3112f0549e38dd7653851b6da1f42ffede`
- [Editable Word handout](02-client/handout.docx) · SHA-256 `4d54789fec0e28cf54acdadb791a2b37a4fc3ed698c2d0950a5a6f635e21c520`
- [PowerPoint with speaker notes](02-client/instructor.pptx) · SHA-256 `4116baabc031379a05b9272d0f2db8528620a7837b69c164a315924c0970e1e7`

### Lab 03. Compare a proxy alias with a direct call

veraPDF passed 106 rules and 15274 checks.

- [Tagged PDF](03-proxy/handout.pdf) · SHA-256 `39ece6211d64581773f226a62b1d8fafc2f16fcfcfb1c2b14a7ddc74ea15409f`
- [Editable Word handout](03-proxy/handout.docx) · SHA-256 `d83f9bfe9e0c23b3692cc2a32be90a6ff554edb84029cb03464c46c7d9078183`
- [PowerPoint with speaker notes](03-proxy/instructor.pptx) · SHA-256 `75fedc75e56aba7c8d8014f80bc6acdd0ae4dc3adf4610fc852f6c75ac05368d`

### Lab 04. Serve a small model with vLLM

veraPDF passed 106 rules and 15264 checks.

- [Tagged PDF](04-vllm/handout.pdf) · SHA-256 `0b06e023666aa8ec6e3a6e4adbb86e7582036d4624cad0bfb6bd55689742ea25`
- [Editable Word handout](04-vllm/handout.docx) · SHA-256 `95d143bd9a3cb0ffd70c112e246b12cb44244b00569c9d728fbb3ce4f1d17809`
- [PowerPoint with speaker notes](04-vllm/instructor.pptx) · SHA-256 `e6c5e849dc9c5f9bbb9d423ea39c22b99947e194339842e792be04297e2a00b5`

### Lab 05. Route chat and embedding requests

veraPDF passed 106 rules and 15201 checks.

- [Tagged PDF](05-routing/handout.pdf) · SHA-256 `14ccb81250c00e6738d1367dd2c5e39741041a2de20c21d03e4e788f68255591`
- [Editable Word handout](05-routing/handout.docx) · SHA-256 `5ad5f9595f188232a35e606273b638b0c204d5a022bf725713242c5ad9f2e459`
- [PowerPoint with speaker notes](05-routing/instructor.pptx) · SHA-256 `796222f1b524a7e8dc5d3c07e05b1120fa158c35f4bfee7b5734af84e6dd0525`

### Lab 06. Recover a queue after a timeout or 429

veraPDF passed 106 rules and 11881 checks.

- [Tagged PDF](06-queue/handout.pdf) · SHA-256 `ab13e60a8f8213bf47704b2f5ff903696a0a94d4b239fd01ecc95aeb8ea07321`
- [Editable Word handout](06-queue/handout.docx) · SHA-256 `ab61669253f0605d5bed6b90f60df6354814ab4e8dca7175dfe1491a4d2a1d40`
- [PowerPoint with speaker notes](06-queue/instructor.pptx) · SHA-256 `27a4c38a0ba23615730f4fadaeb3cca8ad92a94bd505012641703bc473157141`

### Lab 07. Limit concurrent work and fallback requests

veraPDF passed 106 rules and 11989 checks.

- [Tagged PDF](07-limits/handout.pdf) · SHA-256 `f64b4bf30d8b733c6a6e14306631031a4a96f5af8d938b24f8b60aec78a73d6e`
- [Editable Word handout](07-limits/handout.docx) · SHA-256 `28b6114c56dfb279b89f845f2d232700a5877af14e7b81d55e6215255d7e84fa`
- [PowerPoint with speaker notes](07-limits/instructor.pptx) · SHA-256 `edb2f7a23a156db2a639622efe656fe062c2dfb20ac9578b2f4bf98fe48098ed`

### Lab 08. Read a redacted operations dashboard

veraPDF passed 106 rules and 15373 checks.

- [Tagged PDF](08-dashboard/handout.pdf) · SHA-256 `79a4a6ed7bae9a9f1c655b10a218f9a8ba2be20d62b20902b3ba73448b799d6c`
- [Editable Word handout](08-dashboard/handout.docx) · SHA-256 `70345a1ac09e181214d809606729f25efad1179c532e5145f85959dcef511332`
- [PowerPoint with speaker notes](08-dashboard/instructor.pptx) · SHA-256 `e48c7fd316f4b18e3d23e057d858b66822094c05bead76940d8545ab8530b043`

### Lab 09. Diagnose a broken Compose deployment

veraPDF passed 106 rules and 15732 checks.

- [Tagged PDF](09-deploy/handout.pdf) · SHA-256 `703e41beae8623db56a49b3638f32dbcc969a7f2f8693d40306fb5689d24cf9b`
- [Editable Word handout](09-deploy/handout.docx) · SHA-256 `5e723b55b7a2086044e65e2c3df5fcebbc5816d34638ae85bc9bc2d337b5c922`
- [PowerPoint with speaker notes](09-deploy/instructor.pptx) · SHA-256 `bae6bf630ff46124a6f36d95eeb84f479d163d3520e8a8458f231fecd9f100b4`

### Lab 10. Roll back and verify recovery

veraPDF passed 106 rules and 15688 checks.

- [Tagged PDF](10-rollback/handout.pdf) · SHA-256 `48d17ffd8ca5950bb571c2c892fd813ba455f85dd487f066f6d3f5227d23f506`
- [Editable Word handout](10-rollback/handout.docx) · SHA-256 `f77b15638d231d158bfa10a6a7e126f7d522a6e09ea9f4675d1f149ec94ceb49`
- [PowerPoint with speaker notes](10-rollback/instructor.pptx) · SHA-256 `087eaea41d447d8c65c02ede78cddf6e658a166b66a89496af37d669b6980e68`

## Changes after the first check

The first Lab 01 export passed the PDF/UA and WCAG checks in PAC. It showed a Quality failure and an AI warning. We replaced a plain web address with instructions for copying the address printed by the local program. The next Lab 01 export passed Quality. PAC still identified a paragraph containing two comparison commands as a possible list. Each group of commands now uses a real list with one command per item. We placed single stack commands in the related instruction after PAC flagged an isolated line on the Lab 03 service page. In the revised Word sources, numbered headings organize the steps, commands stay near their instructions and the lists contain related items. We exported new PDFs and ran veraPDF again. Earlier results for changed Word files and PDFs do not carry over to these hashes.

## Layout review

The review covered heading order, figure descriptions, captions, link text, table headers, color contrast and reading order. Page and slide renders were inspected for clipped commands, text collisions and misplaced figures. The ten decks have 117 slides with titles and speaker notes. Each handout includes two captioned screenshots with alternative text.
