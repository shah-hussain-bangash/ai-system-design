# NEXUS · What if permission changes after approval?

**Decision.** Recheck the authority to dispatch in the worker. A durable approval captures a past decision. A queue can outlive the grant, reviewer access or tool definition. Checking only when the reviewer signs is cheaper but admits stale work. Invalidating queued items by event alone depends on timely, complete delivery.

## Ownership and cutoff

| Boundary | Owner and consequence |
| --- | --- |
| Proposal → approval | NEXUS records policy and approval against a particular request. The hub's eligibility result cannot serve as approval. |
| Queue → connector | The [worker](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/be0383df7001c6ceff77a6727669a4e06fdd7cbe/backend/nexus/worker.py) claims queued work, checks environment, tool contract, agent generation and grant, then checks approval expiry, payload binding and reviewer authority where required. An invalid check blocks dispatch. |
| Authorization commit → external effect | The worker commits admission before invoking the connector. Later revocation cannot retract a call already admitted. The receiver owns the business effect. |
| Lost response → reconciliation | Treat uncertain execution or an expired dispatch lease as `outcome_unknown`. Look up the original operation and verify scope, arguments and expected effect. Keep an absent or conflicting receipt unresolved for the owner. Do not issue a second purchase merely because the caller timed out. |

The additional database work buys a clear cutoff. Track blocked dispatches by reason, age of unknown outcomes and unresolved receipt mismatches. Add earlier cancellation notifications only if queue age or blocked volume warrants them. Retain worker revalidation.

## Evidence and limits

- The [dispatch ADR](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/be0383df7001c6ceff77a6727669a4e06fdd7cbe/docs/ADR-DISPATCH-REVALIDATION.md) reports [Windows and Linux checks](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/50063176238) at `02c3d4a`, with 10 pure checks and 17 worker/database cases per OS. These include changed reviewer permissions, changed contracts and valid dispatch.
- The [recovery demonstration](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/be0383df7001c6ceff77a6727669a4e06fdd7cbe/docs/PROCUREMENT_RECOVERY_DEMO.md) exercises a lost response after synthetic commit, reopens SQLite and checks one POST and one stored purchase. Its [regression tests](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/be0383df7001c6ceff77a6727669a4e06fdd7cbe/scripts/tests/test_procurement_recovery_demo.py) use in-process transport. The [separate loopback report and external plan](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/be0383df7001c6ceff77a6727669a4e06fdd7cbe/docs/acceptance/EXTERNAL_SANDBOX_VERIFICATION.md) distinguish local HTTPS from pending sandbox acceptance.
- These are owner-reported results, not reruns by this hub. No live ERP effect, production identity acceptance or exactly-once delivery guarantee follows. Next, the receiver owner should verify operation lookup after a lost response against an approved sandbox and compare its own ledger.

[Offline eligibility exercise](../enterprise-ai-procurement/README.md) · [Portfolio](../../README.md)
