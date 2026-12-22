# Operating envelope for a quotation pilot

**Proposed planning exercise.** One API, one worker, PostgreSQL and one original-file volume on a single host. These are targets to test, not measured throughput, configured limits or service commitments.

| Dimension | Assumption or target | How to test |
| --- | --- | --- |
| Users | 20 named users, 5 active concurrently, two independent reviewers in a collision test | Record per-role latency and final decisions |
| Intake | 100 PDFs per working day, typical 2 MiB, test up to 10 MiB and 10 pages | Separate text, scan and mixed Arabic/English cohorts. Include documents beyond the OCR budget. |
| Processing | Assume 15 seconds mean service time, aim for p95 under 45 seconds | Timestamp claim and completion. Track incomplete pages separately. |
| Queue | Peak 2 documents/minute for 15 minutes. Aim for p95 wait under 30 seconds. Investigate oldest queued age over 60 seconds. | Sample enqueue to claim and oldest unclaimed job alongside heartbeat. A stopped worker can leave HTTP healthy. |
| Requests | Proposed p95 under 500 ms for case reads and 2 seconds for comparison. Under 1% unexpected 5xx per day. | Separate expected 4xx, timeouts and low-volume raw counts. Track review conflicts and abstentions independently. |

At 15 seconds per item one serial worker could process **4 documents/minute** before contention. If scans push the mean to 40 seconds, capacity falls to **1.5/minute**. A 15-minute peak at 2/minute leaves roughly eight documents queued. Measure the mix before adding capacity.

## Growth and cost

At 22 workdays/month the pilot adds 2,200 PDFs or about **4.3 GiB/month** at 2 MiB each. Six months of originals at that rate is about **26 GiB**, excluding revisions, SQL, logs and backups. Proposed retention is six months for synthetic inputs and 30 days for diagnostic logs. The data owner must approve retention, deletion, legal holds and backup expiry before real intake. Keep referenced versions until dependent reports can expire.

Budget inputs are OCR CPU-seconds per page, database I/O, storage of all versions and restore copies, network transfer, optional inference and reviewer minutes per unresolved case. Track cost per reviewed quotation and per corrected field. No provider price or spend is assumed.

## Restore a coherent case

Proposed targets are at most **one hour of lost writes** and **two hours to verified service**. A daily backup alone misses that recovery point. Trial hourly coordinated recovery points. Measure disruption before accepting this design.

1. Pause intake and writers. Drain or account for leased jobs. Pair a consistent SQL snapshot and original volume with one manifest of version IDs and hashes. Keep a recoverable copy outside the host.
2. Restore into isolation. Verify counts, sample pinned reports and all manifest hashes. Quarantine missing or mismatched sources. Leave processing disabled on inconsistency.
3. Invalidate restored sessions and reconcile current tenant membership, role changes, withdrawn files and deletions since capture. If an authoritative source is unavailable, keep affected access closed.
4. Reconcile pending reviews with current revisions. Fence old workers, expire abandoned claims and retry only eligible jobs. Check for duplicate evidence and audit gaps. Ask the execution owner to reconcile any uncertain external effects before considering replay.
5. Exercise intake, restricted access and a reviewed report. Record actual data loss and time to verified service, then obtain operator sign-off before reopening.

## Recorded observations

The historical [local verification report](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/7da11e21fc778430e557db4fb3fc0a0c5d5d0194/portal/PORTFOLIO-VERIFICATION-20261201.md) records 6.74 seconds to readiness after an API/worker restart and 35.88 seconds for source pause, capture and resumption. The latter excludes restoring the destination. The private report and [case study](README.md) describe a small rehearsal. Neither timing measures production failover or the proposed load.
