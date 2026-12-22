# NAWA · Bilingual ingestion and worker restart

[Arabic scan release decision](arabic-scan-review.md) · [Loopback HTTP and field accuracy](#loopback-http-and-field-accuracy) · [OCR page limit](#follow-up--six-page-ocr-limit)

**Keep the current queue for the pilot.** All three measured p95 targets held in this local run. A claimed job still took about five minutes to recover. Monitor time under lease separately from queue wait. This run gives no reason to add a broker or shorten the lease.

On 22 December 2026, five demo roles shared one test tenant on historical portal [`6ab697b`](https://github.com/shah-hussain-bangash/nawa-document-intelligence/commit/6ab697bf155ee9ef61deae7cecf81382718c846e). An analyst and admin alternated 30 scheduled uploads over 15 minutes. All five roles read a separate unchanged case 50 ms after each scheduled submission. The driver scheduled arrivals independently of prior responses. Each 2 MiB PDF had two short pages and padding. Scans contained images only.

## Observed latency in milliseconds

| Cohort | PDFs | Queue p95 | Processing p95 | Upload client p95 | Case read p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| English digital | 8 | 12.33 | 262.75 | 307.81 | 182.20 |
| Arabic digital | 7 | 19.34 | 234.10 | 305.97 | 65.34 |
| English scan | 7 | 21.72 | 1,959.00 | 2,020.39 | 110.81 |
| Arabic scan | 8 | 26.99 | 1,340.41 | 1,387.75 | 125.07 |
| **All** | **30** | **21.72** | **1,373.87** | **1,414.69** | **125.07** |
| Proposed target | | <30,000 | <45,000 | — | <500 |

Nearest-rank p95 uses 30 documents and 150 reads overall. Seven or eight documents per cohort make the processing p95 equal to that cohort's maximum. Database triggers measured enqueue to claim and claim to ready before commit. The in-process client waits for background work. The upload route and polling worker could both claim jobs. These results cannot isolate worker capacity.

- **Integrity.** 30/30 reached ready on attempt one, with one version and one completion event each. Both pages used the expected route and had text. All 150 reads returned HTTP 200 and matched their role-specific baseline. This does not establish field accuracy, approval consistency under writes or exactly-once delivery.
- **Resources.** Host CPU averaged 22.28% and peaked at 88.3%. Peak summed process-tree resident memory was 413 MiB, excluding Docker PostgreSQL. The shared Windows host also ran a separate restart drill. These are sampled observations.
- **Recovery.** A temporary database trigger simulated a missed API background claim for one additional scan. After removing it, the harness stopped a real worker after claim and started its replacement. Reclaim took 302.12 s from first claim. Ready was observed 303.42 s from termination, with two attempts, one version and one completion event. This drill is excluded from the latency table.

The slowest client call was 2.02 s. The [earlier 39.88 s delay](text-pilot.md) remains unexplained. Comparison latency, daily error rate, identity changes, backup restore and cost savings remain unmeasured.

## Follow-up · Six-page OCR limit

**Check page coverage before using extracted evidence.** In a second 15-minute run on the same portal revision, every upload returned HTTP 202 and recorded one processing event. Only 26 of 30 reached ready. Each scan contained twelve alternating Arabic and English lines per page. All documents were padded to 2 MiB.

| PDF type | Ready | Needs OCR | Median claim to terminal status |
| --- | ---: | ---: | ---: |
| Digital English, ten pages | 18 | 0 | 0.20 s |
| Bilingual scan, five pages | 4 | 0 | 5.47 s |
| Bilingual scan, six pages | 4 | 0 | 6.59 s |
| Bilingual scan, seven pages | 0 | 4 | 6.44 s |

The seventh scanned page stayed empty in all four cases. Processing ended at `needs_ocr` as expected. Adding workers would leave the per-document limit unchanged. Retain the limit pending a quality and resource test with representative scans. Populated text alone says nothing about field accuracy.

Queue wait p95 was 22.28 ms, processing to either status 6.63 s and case reads 69.54 ms. All 150 reads matched their role-specific baselines. All three latency targets held despite four incomplete documents.

**Upload investigation.** The slowest digital control took 373 ms. The slowest scan sent its final response body to the in-process client at 36 ms. The client returned after 6.68 s because it waited for background work. This explains the new sample only. The original 39.88 s stall did not recur. Keep stage timings and collect host scheduling data if it returns.

[Procedure and intervals](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/5f51e3481fd0df2b03dfc135c2d609d11e1d1780/scripts/portal_workload/TRACE.md) · [Retained observations](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/5f51e3481fd0df2b03dfc135c2d609d11e1d1780/scripts/portal_workload/trace.json) · [Offline checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/5f51e3481fd0df2b03dfc135c2d609d11e1d1780/scripts/portal_workload/check_trace.py) require owner access. These are local measurements. NAWA hosted verification remains blocked and human reproduction is pending.

[Proposed targets](operations.md) · [Diagram scope](diagrams.md) · [Human review status](../../verification.md)

**Owner access required** for the [NAWA procedure and environment](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/45b5e365a71ba6b0e39c00d56edaed87188a3c46/scripts/portal_workload/README.md), [harness](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/45b5e365a71ba6b0e39c00d56edaed87188a3c46/scripts/portal_workload/workload.py), [peak observations](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/45b5e365a71ba6b0e39c00d56edaed87188a3c46/scripts/portal_workload/peak.json), [restart record](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/45b5e365a71ba6b0e39c00d56edaed87188a3c46/scripts/portal_workload/restart.json) and [offline checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/45b5e365a71ba6b0e39c00d56edaed87188a3c46/scripts/portal_workload/check.py). The public eligibility demo runs independently.

## Loopback HTTP and field accuracy

**Keep Arabic scans under manual review.** The [rendering investigation](arabic-scan-review.md) reproduced this historical result and found a fixture defect. All 30 scans reached ready and returned source-bound drafts. Every Arabic draft still lacked all six requested fields. Enforce field checks separately from page coverage and HTTP status.

| Synthetic scans | Fields expected | Exact | Wrong value | Missing | Clean text exact |
| --- | ---: | ---: | ---: | ---: | ---: |
| 15 English | 90 | 90 | 0 | 0 | 90 |
| 15 Arabic | 90 | 0 | 0 | 90 | 90 |

The six fields were supplier, net amount, currency, tax percentage, delivery days and validity date. Every English value cited the expected page. The clean-text control bypassed rendering and OCR. A separate Arabic example showed reversed labels and a missing tax line. Inspect rendered pages, word order and field parsing with an Arabic reader before changing extraction rules.

This third 15-minute run used HTTP/1.1 over local TCP with HTTPX and Uvicorn on the same Windows host. Five demo roles shared one tenant. All 150 reads matched their own case baselines. At p95, uploads returned HTTP 202 in 59.39 ms, queue wait was 16.84 ms, processing took 1.23 s and case reads took 40.49 ms. Draft requests took 19.76 ms at p95.

These are two-page generated scans with repeated layouts and Western numerals. The results establish neither accuracy on independent templates nor deployed capacity. NAWA hosted verification remains blocked. Human reproduction is pending.

[Procedure](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ca97ab83a9b670a13cbd8c01111576f4854b6d20/scripts/portal_workload/HTTP.md) · [Synthetic observations](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ca97ab83a9b670a13cbd8c01111576f4854b6d20/scripts/portal_workload/http.json) · [Scoring code](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/ca97ab83a9b670a13cbd8c01111576f4854b6d20/scripts/portal_workload/score_http.py) require owner access.
