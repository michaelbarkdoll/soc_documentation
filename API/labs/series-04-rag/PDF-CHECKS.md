# Series 4 PDF and Office checks

[Series overview](README.md) · [Platform tests](TESTING.md)

Review date, December 12, 2026. The course includes ten four-page student handouts and the one-page text PDF used by the ingestion exercise. Each SHA-256 identifies the exact downloadable file. A file must be reviewed again after any change.

The Word exports preserve headings, real lists, links, tags and figure descriptions. We inspected page renders, text boundaries, captions, source labels, heading order and image descriptions. Instructors can change the original Word files. The slide review covered unique titles, native tables, speaker notes, contrast and object order. Automated checks do not replace a reader’s assessment with assistive technology.

## Windows PDF results

PAC columns refer to the PDF/UA and WCAG 2.2 requirements that PAC 2026 tests, followed by its Quality and AI checks. The final column uses the separate veraPDF PDF/UA-1 validator. “Clear” means the indicated panel reported no issues. “Pending” means there is no confirmed result for this exact file.

| PDF | Date | Pages | PDF/UA | WCAG 2.2 | Quality | AI | veraPDF UA-1 |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| [Booking source](campus/sources/rooms.pdf) | 2026-12-12 | 1 | Pass | Pass | Clear | Clear | Pass |
| [Lab 01](01-baseline/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |
| [Lab 02](02-ingest/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |
| [Lab 03](03-chunks/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |
| [Lab 04](04-persistence/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |
| [Lab 05](05-hybrid/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |
| [Lab 06](06-rerank/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |
| [Lab 07](07-citations/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |
| [Lab 08](08-roles/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |
| [Lab 09](09-updates/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |
| [Lab 10](10-capstone/handout.pdf) | 2026-12-12 | 4 | Pass | Pass | Clear | Clear | Pass |

## File identities

Use `Get-FileHash -Algorithm SHA256` in PowerShell, `sha256sum` in Linux or `shasum -a 256` on macOS, followed by the path. Compare the complete value, ignoring capitalization.

```text
e2b274df23c452fd398c55a68c1655f759f4f38351743d14f21348badb9d925f  campus/sources/rooms.pdf
22a8c3e376b28acfae56c206bd07ca0f9857ef013d25ff7ade94f2222b0c4a72  01-baseline/handout.pdf
7974a0218e5334a28f9a61922663005e09b5857a12fe0120538f874beba2ce6c  02-ingest/handout.pdf
96a2f4c368034c3d653a212ae7848c448002c19f4554921079aaae640cdc7ec1  03-chunks/handout.pdf
f94d607ad3faa3f3555960df1bc5922fe3e56c5490978d861eb331271b8724ca  04-persistence/handout.pdf
97c799c8c1a363f3bf625f0d866b2f1d0bded14664ad7cab8a3db182dbca3d71  05-hybrid/handout.pdf
f52836f97c806ab12c692409dfd336fb544027818c02e64f7038f5f4a314fe8d  06-rerank/handout.pdf
b2fd6602f5b840132c8438ac9cc5ca7b2bb36eb8f731f1f70dce2e09253ed0f1  07-citations/handout.pdf
11d8515f560f6cb847234c1d4ac49e4ad74f6631cb14de8feffd03fc149fe531  08-roles/handout.pdf
8855ffbbf28fba4f888a47ef14a5a959994b12500057bc50ec565591256e793f  09-updates/handout.pdf
82e4405fd6154480a9cb14f2563c2e0b32f1bdf3e7826c760b575d822823d1a6  10-capstone/handout.pdf
```

## Microsoft Accessibility Checker on Windows

| Lab | Word | PowerPoint |
| --- | --- | --- |
| 01 | Clear | Clear |
| 02 | Clear | Clear |
| 03 | Clear | Clear |
| 04 | Clear | Clear |
| 05 | Clear | Clear |
| 06 | Clear | Clear |
| 07 | Clear | Clear |
| 08 | Clear | Clear |
| 09 | Clear | Clear |
| 10 | Clear | Clear |

## Review notes

The first exported handouts used bold text for “Check your setup.” PAC’s AI check flagged a missing heading. We applied the Word Heading 2 style to that section, re-exported all ten documents and repeated the checks on the new files. The handbook source PDF was unchanged.

Word’s Accessibility Assistant reported zero issues in all five categories on each handout. PowerPoint’s Accessibility Checker reported “Good to go” on each slide deck. Each review copy matched its original by SHA-256. All 40 final handout pages were also inspected visually.

## Editable file identities

```text
8fb85c3639933411079aadcbcbae36a2c1540e4abf2becb13a6f0b98cba1ba35  01-baseline/handout.docx
294689bd258b528204a4990ca8aed50321f692244b208aa60a170d99b5b42250  01-baseline/instructor.pptx
258d3e4cb7e703288fb49d904248db85911fae362d1f2a3538a11c0f76e2d3e0  02-ingest/handout.docx
2d0e963e2f3df95e272a803b06968ff3855892577badca6f7d5fe8ba283253bc  02-ingest/instructor.pptx
c4936af6774486e359e873ce728352c5b63e79de43edc112d19bf582a8688728  03-chunks/handout.docx
8e8a7d9e04b1f4d39585f4f77e0c0e2d3aa7f6de9089e7796fa91972e84cb91d  03-chunks/instructor.pptx
f4f50d47fe214b99dd2882a788a10af88a51b5e4af445d8493566e982084ddcf  04-persistence/handout.docx
2c8158b074e6af000d506bb3e447406c061fccf6aada7cee067cd24947037e2a  04-persistence/instructor.pptx
c135462824792ec5974215d31cbfb97e2ea2c5773345e23e01d2f3db9bc5b4e8  05-hybrid/handout.docx
5f3e0290281137e08d05828a16bf95cda3e40337738b3e48112951a05b065309  05-hybrid/instructor.pptx
efa47ae542f74d782c44bfa30e00ede568da5655dbf18efc1954d5cc2a6981c9  06-rerank/handout.docx
29a627c6e3cce16b2677ec22164a4799368bf05bba79f0848426966a482dab2f  06-rerank/instructor.pptx
23590a9e772590707610cd931db28446c55ac5543cff0f84a9019d472190be62  07-citations/handout.docx
a090a9485c1edc3111122e5cc4f3356527d7bab827bcd1e76ec28d290c8b84fb  07-citations/instructor.pptx
8f34ea26f2c5694130a264f951e79ab6983c4ad51b2f82720bf05c58febd4fe3  08-roles/handout.docx
3b6720336899f6ea4d3d5ba6f610fb51edaf726ae57e0470208729a4d1c05bca  08-roles/instructor.pptx
e58ce6f0aac722e6ac835721d22f6dafe1bc90e04e97636ab33349f9b9e0f0ab  09-updates/handout.docx
90c622d6765ce5975b4a30eecbc48a20073613e2fae5fc9316cbde2a1a3cefd6  09-updates/instructor.pptx
2829f3b5905c854eacb5aabb4294b01e6253f9fba6f558ba8cf8f802ab4a9b07  10-capstone/handout.docx
22d80117fe0693fbdda62e0becf5ac9afc25c5a14c09a9310736a5d188da24a7  10-capstone/instructor.pptx
```

**Scope of review.** These results cover the checks named above. A student usability study with assistive technology was outside this review.
