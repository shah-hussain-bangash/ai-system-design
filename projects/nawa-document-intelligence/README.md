# NAWA Document Intelligence architecture

[Review API contract](review-api.md) · [Decision records](decisions.md) · [Workload and recovery plan](operations.md) · [Diagram gallery](diagrams.md)

**Reading guide.** The review and extraction paths below describe portal v0.6.6 at `6ab697b`. The diagrams are explanatory views of that historical design. The deployment and recovery reports each identify their own revision. Private references require access. The public eligibility example is a separate synthetic projection.

[Public project portfolio](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio) · [Live NAWA demo](https://nawa-document-intelligence-demo.onrender.com/)

The application source repository is private. Pinned code, CI runs, and detailed reports linked to it require access. The summaries below preserve the dates, revisions, and scope of the recorded work.

The portal v0.6.6 baseline is [`6ab697b`](https://github.com/shah-hussain-bangash/nawa-document-intelligence/commit/6ab697bf155ee9ef61deae7cecf81382718c846e). The proxy, Compose and workflow implementation was tested at [`b461012`](https://github.com/shah-hussain-bangash/nawa-document-intelligence/commit/b461012d556b52504f212a1a750b2e2e8929836e). [`7da11e2`](https://github.com/shah-hussain-bangash/nawa-document-intelligence/commit/7da11e21fc778430e557db4fb3fc0a0c5d5d0194) adds documentation and evidence for that implementation. The historical local Keycloak and interrupted-worker experiments have their own revision and environment.

The Python demo and WPF 1.0.0 on the [application default branch](https://github.com/shah-hussain-bangash/nawa-document-intelligence) have separate persistence and review models. This entry describes the full portal.

## Live preview topology

The [Render deployment image](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/092cae08086777c99dbdfd0037784435e0c2e923/portal/Dockerfile.render) at `092cae0` builds the browser client and serves it alongside the FastAPI API in one container. The preview uses inline OCR, temporary SQLite storage, and a shared demo sign-in. This profile trades durable state and independent worker recovery for a small footprint and a reproducible public walkthrough. The service boundaries and recovery findings below describe the separate local reference stack. [Render configuration](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/092cae08086777c99dbdfd0037784435e0c2e923/portal/RENDER-PREVIEW.md)

## Implemented service boundaries

```mermaid
flowchart LR
    Analyst["Analyst or reviewer"] --> Web["React UI and Nginx"]
    Web --> API["FastAPI identity, evidence and review"]
    API -. "OIDC mode" .-> IdP["Configured identity provider"]
    API --> DB[("PostgreSQL or SQLite")]
    API --> Evidence[("Versioned originals")]
    Worker["Ingestion worker"] --> DB
    Worker --> Evidence
    Worker --> Parser["Bounded parser and OCR"]
    API -. "Configured retrieval profile" .-> Models["Approved model or embeddings"]
```

| Boundary | Responsibility and state | Failure behavior |
| --- | --- | --- |
| React browser and Nginx | Static SPA, same-origin forwarding of `/auth/`, `/api/` and `/health/`. Browser holds a session cookie and sends a CSRF token on mutations. | API not ready produces a proxy error. The reference update adds Docker service DNS re-resolution and checks readiness through the proxy. |
| FastAPI identity and requests | Demo identities are local and synthetic. In OIDC mode the callback validates state, PKCE, nonce and signed claims, then resolves an explicitly provisioned tenant membership. A server-side session carries the actor and is rechecked against membership. | Invalid callbacks, revoked memberships and inappropriate roles fail closed. A local Keycloak test is historical evidence for this boundary. |
| SQL and original-file volume | SQLite for one-machine setup, PostgreSQL for the multi-service Compose profile. SQL stores tenant-scoped requests, job leases, document version metadata, decisions, and audit events. Original bytes live in a separate persistent filesystem volume. Versions store hashes and are pinned by the case/report. | API restart preserves both volumes. A database-only restore cannot recreate missing document bytes. Application filtering and composite database constraints are used. PostgreSQL row policies still need separate implementation. |
| Worker and isolated parser | Upload returns acceptance and persists a queued ingestion job. A worker claims a lease, runs a bounded parser subprocess and writes text, page provenance and status. Optional Poppler/Tesseract OCR handles scans. | Unreadable pages carry explicit status and warnings. Expired leases allow bounded retry. An outdated execution token cannot publish after another worker claims the job. |
| Retrieval and model routing | Authorization and classification checks precede retrieval. The default runs extractively. Configured local or approved model modes can answer from scoped citations. Optional dense retrieval is classification-gated. | Unsupported sources, missing evidence or invalid responses can produce abstention or an explicit error. The synthetic reference rehearsal uses the extractive route. |
| Comparison, review and reporting | Analyst reviews extracted values against exact source versions. A deterministic graph checks and compares the cases. A different reviewer records a decision against the current revision. JSON and print reports pin the original source versions. | Stale inputs can invalidate an open decision. A completed report retains its pinned versions. The synthetic approval path records a simulation and does not call a purchasing system. |

[Proxy and browser deployment](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/b461012d556b52504f212a1a750b2e2e8929836e/portal/apps/web/nginx.conf) · [Identity](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/6ab697bf155ee9ef61deae7cecf81382718c846e/portal/backend/src/uae_ai/api/auth.py) · [Database and volume layout](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/b461012d556b52504f212a1a750b2e2e8929836e/portal/compose.yaml) · [Worker](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/6ab697bf155ee9ef61deae7cecf81382718c846e/portal/backend/src/uae_ai/worker.py) · [Versioning and extraction](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/6ab697bf155ee9ef61deae7cecf81382718c846e/portal/backend/src/uae_ai/api/history.py) · [Comparison, approvals and reports](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/6ab697bf155ee9ef61deae7cecf81382718c846e/portal/backend/src/uae_ai/api/workspace.py)

## Design trade-offs and alternatives

| Decision | Benefit and cost | Alternative and when to revisit |
| --- | --- | --- |
| Modular API plus separate worker | A single API keeps tenant validation and review rules together. A separate worker contains long parse work. Polling and database leases add DB load. | A dedicated queue is a candidate when retry volume, age of oldest queued job, or concurrent intake requires isolating queue traffic from ordinary SQL. |
| Filesystem originals with SQL metadata | Local reproduction uses small, simple dependencies. A separate volume requires coordinated backup, read/write access and lifecycle controls. | An approved object store could support multiple API/worker hosts. Test checksums, IDs, authorization, retention and restore before changing the storage boundary. |
| Deterministic extraction and decisions with optional models | Typed values, page pointers and decimal math are reviewable. Layout and OCR variability leave inputs for manual review. | Expand OCR and extraction only with labeled bilingual datasets and report accuracy, coverage and abstention by document layout. |
| Synchronous comparison with idempotency and revision checks | Short local comparisons return the decision request in one session. Large cases can contend with API traffic or outlast request timeouts. | Move comparison to the leased job system if measured latency and request budgets justify it. Preserve source pins, idempotency and independent approval. |
| Demo identities and production OIDC | Local users can repeat the same steps without a company account. Organizational use depends on identity configuration, provisioning and role separation. | Company staging with an approved test realm can verify MFA, offboarding and sign-out. The [local MFA rehearsal](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/102f1ab2a67eb818044829b33d439a71cf6f23f2/docs/07-case-study/NAWA_BROWSER_MFA_VERIFICATION.md) covers one synthetic reviewer. |

## Scale and failure assumptions

The later [worker-only Compose configuration](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/157e1d465299eab03db5e98e6cfafeb1b37d0e58/portal/compose.yaml) routes intake through the independently monitored worker. A database-backed API can remain ready while queued work ages during a worker outage. The [worker status module](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/157e1d465299eab03db5e98e6cfafeb1b37d0e58/portal/backend/src/uae_ai/worker_status.py) exposes a local heartbeat and aggregate diagnostics. This keeps worker backlog distinct from web readiness and allows queued work to survive a worker restart.

The local reference recorded recovery after an actual API address change while Nginx remained running, and after restoring the original-file volume with PostgreSQL into fresh storage. Both report hashes and a pre-backup withdrawal were verified. Production traffic and post-snapshot identity decisions remain separate failure scenarios. [Dated verification](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/7da11e21fc778430e557db4fb3fc0a0c5d5d0194/portal/PORTFOLIO-VERIFICATION-20261201.md)

The reference run uses one Docker host, one API, one worker, one PostgreSQL service and one shared evidence volume. It supports conclusions about that topology and workload. Additional workers, horizontally scaled API, encrypted object storage, managed PostgreSQL and SSO are deployment proposals. Before choosing target sizes, collect concurrent intake throughput, document sizes/pages, OCR duration, worker backlog, latency percentiles, database and storage growth, and recovery history. Review session revocation, stale lease protection and authorization during failover. Historical local recovery evidence records interrupted-worker behavior, with its original revision and scope. [Workflow and recovery benchmark](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/102f1ab2a67eb818044829b33d439a71cf6f23f2/docs/07-case-study/NAWA_WORKFLOW_AND_RECOVERY_BENCHMARK.md)

[Follow-up scan, worker and rollback record](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/492fd18f5e51d40290f2d65db38ebec2924b6bd5/portal/SCANNED-AND-OPERATIONS-20261201.md)
