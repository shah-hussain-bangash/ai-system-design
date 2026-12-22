# NAWA architecture decisions

Retrospective decisions for the [local reference](README.md). The thresholds below are proposed review triggers for the [pilot workload](operations.md). They are not capacity measurements.

## 01 · Keep case logic in a modular API

Review, evidence access and case state need a shared transaction and one team can operate them. Separate review, identity and comparison services would allow independent delivery but introduce cross-service consistency and failure handling. Keep them in one API with an isolated worker for long processing. A process failure can interrupt multiple features and shared releases can delay changes. Revisit if two teams repeatedly block releases or a measured workload needs independent scaling. Multi-team deployment and partial outage behavior remain untested.

## 02 · Store ingestion work in SQL

The worker must recover accepted uploads. An in-memory queue loses pending work on restart. A separate broker adds delivery semantics and a second store to reconcile. SQL leases keep status beside document metadata and allow bounded retry. Polling competes with review traffic and stalled workers can accumulate work even while HTTP stays healthy. Measure lease expiry, lock wait and oldest queued age. Compare a broker plus transactional outbox if queue age exceeds 60 seconds in three peak windows and SQL contention is the cause. Broker failover and multi-worker fairness are unverified.

### Rejected for this pilot · broker plus transactional outbox

A broker could isolate bursts and let consumers scale separately. At the [assumed peak](operations.md#when-would-a-second-worker-pay-off), adding a broker leaves a 40-second OCR worker just as slow. It also requires outbox publication, duplicate handling and replay monitoring. Retain SQL leases while parsing is the bottleneck.

**Reopen the decision** if the oldest job exceeds 60 seconds in three peak windows and tracing attributes slow case reads to queue polling or locking despite spare worker capacity. Replay the same bursts with an outbox and broker. Require p95 case reads below 500 ms, p95 queue wait below 30 seconds and no lost jobs or duplicate published results after interrupting a consumer. Until then the alternative remains untested.

## 03 · Keep original bytes outside the database

One host can mount the same persistent volume in the API and worker. Database blobs simplify snapshot ownership but enlarge SQL restores. Object storage adds a network and permission boundary. A volume keeps local retrieval simple at the price of coordinated snapshots. Lost bytes cannot be reconstructed from metadata. Revisit before a second host, or when rehearsed restore exceeds two hours. Require version, checksum and permission parity before moving. Object-store recovery is untested.

## 04 · Prefer labelled extraction for the initial forms

A reviewer needs the exact page behind a price. Rules are deterministic and can leave conflicting values blank. Template variation can increase manual review. Model assistance could improve coverage but adds evaluation, privacy, latency and cost obligations. Compare it offline only if over 20% of mandatory fields remain unresolved on a new representative sample. Require separate Arabic and English results, citation checks and an incorrect-value budget signed off by the process owner. No production distribution or model benefit is established. [Small synthetic study](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/bilingual-quotation-evaluation.md)

## 05 · Queue parsing, keep comparison synchronous

Inline OCR ties request duration to scan quality. Queueing everything adds polling and stale-state handling to short comparisons. Accept intake first and let a leased worker parse pages. Return small comparisons inline so the reviewer sees the current revision. Long comparisons can time out after writes. If comparison p95 exceeds two seconds over three normal peak windows, profile SQL and input sizes before proposing a queued comparison. Preserve revision checks and request deduplication. Large-case behavior under load is unknown.
