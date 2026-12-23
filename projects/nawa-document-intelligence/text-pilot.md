# NAWA · Text PDF pilot

**Decision.** Keep the SQL queue for this workload. The test driver waited for readiness before the next upload, so it cannot establish capacity under backlog. The slowest normal claim took 90.15 ms, but one interrupted claim took about five minutes to recover. Monitor the age of **processing** jobs as well as queued jobs. A broker trial would need evidence of SQL contention, and a shorter lease would need a slow-parser test to rule out premature reclaims.

## One local run · 22 December 2026

[Historical portal v0.6.6](https://github.com/shah-hussain-bangash/nawa-document-intelligence/tree/6ab697bf155ee9ef61deae7cecf81382718c846e/portal) (owner access required). Windows, i9-12900KF, Python 3.12.15, locked runtime dependencies, local originals and disposable PostgreSQL 16.15 in Docker. The application ran unmodified. A separate recovery exercise shared the host and used its own database.

| Interval in milliseconds | Samples | Median | p95 | Max | [Pilot target](operations.md) |
| --- | ---: | ---: | ---: | ---: | --- |
| Queued → processing | 30 | 9.96 | 18.24 | 90.15 | p95 < 30,000 |
| Processing → ready | 30 | 182.54 | 367.91 | 427.42 | p95 < 45,000 |
| Queued → ready | 30 | 190.98 | 437.65 | 458.06 | — |
| Upload call including background work | 30 | 224.80 | 950.63 | 39876.87 | — |
| Case GET | 150 | 39.48 | 66.01 | 109.75 | p95 < 500 |

[Per-arrival timings](text-pilot.csv) contain no case identifiers. Sort each series and take rank `ceil(0.95 × n)` starting at one. Pool all five read columns. Divide microseconds by 1,000 for milliseconds. Queue and processing boundaries are PostgreSQL after-row trigger timestamps (before commit). Client timings use a monotonic clock.

**An upload stalled outside the measured queue interval.** Sample 24 took 39.88 seconds in the client while the database recorded 0.458 seconds from queued to ready. The harness waited for that call and its reads, so sample 25 started 9.96 seconds late. Both samples remain in the results. This is a paced test with a delayed arrival, not a fixed-rate load generator. The two clocks cannot locate the delay. Trace request receipt, file write, database commit and response completion on the next run before attributing it to any component.

### Repeat with owner access

1. Start a fresh test database, demo authentication, extractive mode and OCR off. Run the portal through FastAPI TestClient with one worker process. Record database clock timestamps on document insert and status updates. The [upload route](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/6ab697bf155ee9ef61deae7cecf81382718c846e/portal/backend/src/uae_ai/api/workspace.py) also schedules ingestion. Either path can claim work. This run did not attribute claims to a process.
2. Schedule a unique English text PDF every 30 seconds at offsets 0–870 seconds, rotating five analyst sessions. Generate ten pages with ReportLab 5.1.3, one short quotation line per page, padding with a PDF comment to 2 MiB. Check HTTP 202 and ten nonempty pages at ready. All 30 reached ready on attempt one.
3. After each upload call returns, release five concurrent reads of the same two-quote case using a barrier. All 150 returned HTTP 200. TestClient waits for background tasks, so upload time includes their execution. Reads may benefit from caching and do not measure simultaneous upload traffic, network latency or independent user identities.

### Interruption drill

In a separate database, terminate the submitting process after observing a committed processing claim. Start the [polling worker](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/6ab697bf155ee9ef61deae7cecf81382718c846e/portal/backend/src/uae_ai/worker.py) with the original files intact. Keep the real 300-second lease and two-second poll interval. The document was still processing at probe after roughly four minutes. The second claim occurred 300.35 seconds after the first. The observer saw ten populated pages and two attempts after 301.52 seconds from termination, including polling delay. This single recovery is excluded from normal percentiles. It does not demonstrate backup restoration, duplicate-free external delivery or an availability guarantee.

**Next measurement.** Repeat with scanned and mixed-language pages while reads overlap ingestion. Track oldest queued age, time under lease, incomplete pages and SQL lock waits across three peaks before changing worker count. The [cost scenario](operations.md#when-would-a-second-worker-pay-off) remains an estimate. This trial did not test the full day, OCR, comparison latency, live permissions or approval collisions.
