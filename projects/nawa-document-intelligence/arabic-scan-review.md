# Arabic quotation scans · Release decision

**Keep manual review in place.** One of the held-out variants produced 4% tax from an 8% source. Its page citation was correct. A correct citation cannot verify a financial value.

**Independent bilingual review is pending.** NAWA revision ef0b83cecc55 prepares 48 shuffled synthetic pages for offline transcription without predictions or expected values. A coordinator checks disagreements against each image. No response has been collected. This exercise can identify fixture errors. Supplier acceptance needs separately authorized documents and independent labels.

## Local integration check · 23 December 2026

| Check | Observed result | Decision |
|---|---|---|
| Portal integration | 447 passed, one warning in 170.50 seconds | Local compatibility only |
| Workload regression | 53 passed and five projection replays completed | Saved examples are reproducible |
| Web application | Offline dependency install and build passed | No deployment |
| Saved sequence quality | 10 wrong and 312 withheld among 432 Arabic fields | Keep financial entry manual |
| [Hosted portal run](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/51269491734) | Failed with zero recorded job steps | Cause unconfirmed |

Windows and CPython 3.12.15. The isolated Git tree `5faaa3158f91d43888c8c3e4854e25f356b54503` combined the [portal candidate](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/56) plus local audit `f00a9a2b5e55`, workload scripts `ef0b83cecc55` based on [the evaluation PR](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/54), and the three dependency files from [PR #57](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/57) at `3965fd12d1e3`. Verified the PyJWT 2.15.1 import using a separate package directory over the existing test environment. A clean install from the full locks, hosted runner execution and production identity remain unverified. The rehearsal ran locally. The [audit changes](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/58) and [evaluation evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/59) are in separate PRs that require repository access. Earlier counts below describe their own revisions.

## Why the initial result changed

The [original HTTP study](bilingual-pilot.md#loopback-http-and-field-accuracy) scored 0/90 on 15 generated Arabic scans. The fixture generator had reordered Arabic text before a renderer applied right-to-left layout a second time. The reversed label appeared in OCR word data before normalization.

A paired offline replay reproduced all 30 original PDF hashes and outputs. Applying layout once improved the Arabic result to **56/90 exact**, with 34 withheld and zero incorrect. English stayed at 90/90. Clean text stayed at 90/90 for each language. This isolates a fixture defect on the historical portal. It does not measure a production OCR upgrade.

Tax and validity still scored 0/15 each in that corrected Arabic group. One OCR line lost its percent sign and a date changed order. The parser withheld both. Do not infer a rate or silently reorder an ambiguous date.

## Separate evaluation

Before scoring, the [acceptance plan](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/a43aea8ca1d20571cff26fd1f538a922b1eca553/scripts/portal_workload/PLAN.md) required zero incorrect values, correct cited pages and at least 90% exact per financial or validity field in each language group. The [synthetic stress set](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/a43aea8ca1d20571cff26fd1f538a922b1eca553/scripts/portal_workload/SCANS.md) used six existing held-out sources distinct from development, six rotations and four Arabic-Indic rerenders. These are correlated variants. The sources had been used in earlier NAWA studies.

| Field | Exact | Wrong | Withheld | Correct page / returned |
| --- | ---: | ---: | ---: | ---: |
| Net amount | 2 | 0 | 14 | 2/2 |
| Currency | 7 | 0 | 9 | 7/7 |
| Tax | 3 | 1 | 12 | 4/4 |
| Validity date | 3 | 0 | 13 | 3/3 |
| Delivery days | 2 | 1 | 13 | 3/3 |
| Supplier | 10 | 0 | 6 | 10/10 |
| **Total** | **27** | **2** | **67** | **29/29** |

**Failed.** OCR changed 19 days to 6 on an Arabic original and 8% to 4% on a mixed-language numeral variant. Normalization retained the incorrect digits. The historical parser accepted both plausible values. All 36 rotated slots were withheld. Clean text matched 96/96. Each stress case had one page, so page accuracy was a weak check.

## Approval boundary

The [newer portal proposal](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/4058994c84f45f4229128de0666b2384e4a25c25/portal/EXPLICIT-QUOTATION-VALUES.md) removes prefilled quote values and requires explicit tax and currency alongside amount, validity and delivery. Missing inputs returned 422. Stored incomplete quotations returned 409 before comparison or a simulated decision, even with a matching snapshot. Existing materialized defaults still need owner review. No external purchase was attempted.

Locally, 421 integration tests and the web build passed. The separate evaluation suite passed 25 integrity and regression tests. Its quality gate failed as required. NAWA hosted verification is blocked. Independent bilingual review remains pending. Review the original images and word order, then use a fresh blind set before reconsidering release. [Stage evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/a43aea8ca1d20571cff26fd1f538a922b1eca553/scripts/portal_workload/scan-evidence.zip) and NAWA implementation links require owner access.

## Candidate safeguard · Withhold values at review

The [follow-up portal change](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/953de305df5b0303c97ac16ed26a3f6041907df8/portal/SCAN-WITHHOLDING.md) leaves amount, currency, tax, delivery duration and validity blank whenever a quotation contains an OCR page. This includes mixed documents and the display of earlier extractions. Original excerpts remain visible for checking against the source. Analysts must enter values explicitly. The trade-off is additional manual work even for correctly recognized English scans.

Replaying 76 archived inputs through the draft projection withheld all 380 protected slots. The replay used saved OCR text from correlated fixtures. A fresh paired diagnostic reproduced the earlier scores. **Recognition quality still failed.** Local validation passed 430 integration tests with one warning and the web build. Independent bilingual review and NAWA hosted verification remain outstanding.

An offline check of a synthetic snapshot flagged all 22 quotes, including two deliberately missing amounts. AED and 5% VAT also matched legitimate fixture values. Treat matches as review leads only. Prioritize pending decisions and compare each with the pinned source before correction. No real quotation was assessed or changed.

<details>
<summary>Eight follow-up experiments and their limitations</summary>

## Rotation study and integration check

**Keep manual entry.** Six synthetic PDFs at four rotations exposed a wrong amount in the historical parser. It returned 65.00 for 3,825.00. A rule requiring a clear winning orientation withheld every field. Grouping identical readings after inspecting the failure recovered 48/48 English, 8/48 Arabic and 4/44 mixed-language fields. The exploratory reader made no wrong predictions on these reused cases, but withheld 80/140 labeled values, including every Arabic amount, tax and validity date. Four intentionally conflicting tax slots stayed empty. This fails the quality criteria.

The [portal candidate](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/56) withheld all 120 protected slots on the new replay. This checks structured draft output only. The application and [workload study](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/54) were combined locally. The portal suite passed 430 tests with one warning and the web build passed. The diagnostic revision `921b2eb5c7bc` adds the rotation evidence and guard replay. Independent bilingual review, hosted NAWA verification and deployed capacity remain open.

## Field crops and font dependence

Keep manual entry mandatory. A local fixed-form reader scored 95/96 on development fields but only 24/96 on 24 synthetic pages in an unseen font. It withheld 72 fields, including every Arabic field, because it could not reliably identify the rows or digits. A separate experiment registered the font and sizes in advance and used 24 new pages. It returned 93 exact values and withheld two Arabic taxes and one date. Neither run emitted a wrong value on its sample. Both failed the per-field release criteria.

The registered-font result cannot establish supplier-document accuracy. NAWA revision `c54215e75888` preserves the images, crops, trace data and scoring procedure in `scripts/portal_workload/FIELD-CROPS.md`. No portal behavior changed. Independent bilingual validation remains pending.

## Why agreement is insufficient for scanned amounts

Two readers processed the same 48 synthetic forms in two unfamiliar fonts. Expanding the reference fonts increased exact fields from 56 to 160 of 192. Incorrect outputs also rose from 2 to 13. Both readers misread the same 12% tax as 13%. The glyph trace showed ٢ read as ٣ before normalization. Agreement and a plausible tax rate would both have missed the error.

**Reject automatic use.** The [portal candidate](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/56) cleared 192/192 structured fields in a direct draft projection replay. Routing and live approvals were outside this check. NAWA commit `6c4ab57a7da9` records the paired results in `scripts/portal_workload/CROSS-FONT.md`. Independent bilingual review is pending.

## Why the numeral correction stays offline

Checking upper strokes corrected 13 known ٢/٣ errors on replay, but also withheld 12 previously correct fields. On fresh naturally spaced synthetic Arabic tokens in two unfamiliar fonts, exact values fell from 94/96 to 40/96 with no wrong emissions in either arm. All 48 reduced-resolution Arabic tokens were withheld by the candidate. The test supplied each field crop and type.

In a separate experiment on familiar fonts, doubling the native rendering size raised candidate matches from 66/96 to 90/96. This cannot establish recovery from already degraded scans. Keep manual entry and require independent transcription before reconsidering the decision. NAWA revision `d22e1f520225` records both trials in `scripts/portal_workload/NUMERALS.md`.

## Low-resolution scans

Keep manual entry. Grayscale comparison recovered 46/48 withheld development values but misread four values on 216 fresh Arabic crops. A second rule could veto a prediction without changing it. On another 216 Arabic crops, both readers agreed on four errors, including tax 13 read as 12. Shared segmentation and recognition can produce the same error twice.

The portal candidate cleared all eight wrong predictions in direct draft projection tests. These synthetic checks do not establish live approval safety or bilingual acceptance. See NAWA revision 44046f5e4a00, scripts/portal_workload/LOW-RES.md.

## Pretrained line OCR and financial risk

A warmed CPU benchmark on the same synthetic crops measured median recognition times of 4.84 ms for Tesseract and 87.41 ms for the stroke reader. Tesseract returned 80 wrong Arabic tax rates and only six exact Arabic values across 432 fields. All 144 English controls matched. These are isolated crop times with the language supplied. Neither reader met the Arabic criteria.

Keep manual entry. Direct projection through the [portal candidate](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/56) cleared all 80 wrong structured predictions. NAWA revision 203187b52208 records model hashes, raw readings and the timing procedure in scripts/portal_workload/PRETRAINED.md. No independent human acceptance is implied.

## Neural reader and confidence limits

A locally trained glyph reader matched 107 of 432 Arabic fields on reused crops and withheld the rest. In a second synthetic trial it changed tax 14 to 64 and a 2035 date to 2025. Both errors passed three readings of the same image. Those readings share a model and cannot provide independent confirmation.

Keep manual entry. Direct draft projection cleared both wrong predictions. NAWA revision b43155426e58 records the training procedure and results in scripts/portal_workload/NEURAL.md. Independent bilingual acceptance remains pending.

## Sequence decoding and missing digits

Reading complete number strings recovered 34 of 144 fresh synthetic Arabic amounts versus three for the digit classifier. It also introduced five wrong amounts. Across all 432 Arabic fields, the sequence reader made 17 errors compared with three for the digit classifier. A 12% rate became 2% even though the surviving digit scored highly at two image scales.

Keep manual entry. The [portal projection](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/56) cleared all 27 wrong predictions across archived and fresh trials. The reader remains offline. NAWA revision 48392cbb6abb records the paired results and reproduction commands in scripts/portal_workload/SEQUENCE.md.

</details>
