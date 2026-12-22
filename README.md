# Enterprise AI Architecture

**Shah Hussain Bangash** · Dubai, UAE · [GitHub profile](https://github.com/shah-hussain-bangash) · [LinkedIn](https://www.linkedin.com/in/shah-hussain-bangash-8b3b87141/)

I design AI systems that let people check the source of an answer, control what an agent can do and recover when a service fails.

[NAWA diagrams](#nawa-bilingual-quotation-review) · [PDF pipeline](#document-processing-pipeline) · [Review API](#review-api) · [Data model](#data-model) · [Architecture decisions](#three-design-decisions) · [Engineering evidence](#engineering-evidence)

## NAWA bilingual quotation review

A procurement analyst needs to compare Arabic and English quotations. If a supplier revises a price, how can the reviewer tell which document supported the original decision?

NAWA connects extracted fields to source pages. A separate reviewer decides on the current revision. Completed reports retain the source versions used in that review.

[![Analyst checks a quotation, NAWA presents source evidence and an independent reviewer records a decision.](diagrams/nawa/review-workflow.png)](diagrams/nawa/review-workflow.png)

[Editable Draw.io source](diagrams/nawa/NAWA-Architecture-v3.drawio) · [Technical case study](projects/nawa-document-intelligence/README.md) · [Synthetic demo](https://nawa-document-intelligence-demo.onrender.com/)

### Local deployment

The React portal sends requests through Nginx to FastAPI. A separate worker claims queued jobs and extracts text. PostgreSQL holds job state and review records. A persistent file volume holds the original quotations.

[![Local Compose deployment showing the API, worker, isolated parser and two persistent stores.](diagrams/nawa/system-design.png)](diagrams/nawa/system-design.png)

The public demo runs inline OCR with temporary SQLite storage. It demonstrates the review workflow. The diagram above describes the separate local Docker Compose setup.

### Document processing pipeline

Consider a two-page supplier quotation. The first page contains selectable text and the second is a scanned price sheet. NAWA reads the first page directly and attempts OCR on the second when the tools, language packs and page budget allow it.

[![PDF intake, page-level OCR fallback, document readiness, bilingual field extraction and analyst review.](diagrams/nawa/document-pipeline.png)](diagrams/nawa/document-pipeline.png)

[Editable Draw.io pipeline](diagrams/nawa/NAWA-Document-Pipeline.drawio) · [Portal architecture](projects/nawa-document-intelligence/README.md)

| What the portal finds | What happens next |
| --- | --- |
| A page still has no text | The document stays in `needs_ocr`. Retry processing or supply readable text before requesting a draft. |
| The document changed since the analyst opened it | The draft request returns HTTP 409. Refresh and review the current version. |
| Two labelled net amounts disagree | The draft flags the amount as ambiguous and leaves the value blank. The analyst checks the page evidence. |
| All required values appear clear | The analyst still checks the original before comparison. An independent reviewer decides on the case. |

This diagram follows the local portal at revision `6ab697b`. Its quotation extractor matches Arabic and English labels using rules. It does not call an LLM or infer arbitrary table layouts.

### Review API

What happens if a reviewer clicks **Approve** twice, or a supplier replaces a quotation while the review is open?

[![FastAPI checks the reviewer, handles repeated decisions, validates current evidence and commits the decision.](diagrams/nawa/review-api.png)](diagrams/nawa/review-api.png)

[Editable Draw.io diagram](diagrams/nawa/NAWA-Review-API.drawio) · [Portal architecture and scope](projects/nawa-document-intelligence/README.md)

The arrows show the path for a pending review. A matching retry of a completed decision returns the case immediately. A conflicting retry returns HTTP 409. If two reviewers submit at once, the API checks that the approval is still pending and the case revision still matches before committing. A conflicting update rolls back.

This view documents the portal v0.6.6 decision handler at revision `6ab697b`. Approval is simulated. No purchase order is sent.

### Data model

If a supplier submits version 3 of a quote, a report based on version 2 must still identify the earlier evidence. The case stores the document IDs and version numbers in JSON. The application checks them before accepting a review decision.

[![Eight selected NAWA tables showing evidence versions, extractions, workflow runs, approvals and audit events.](diagrams/nawa/data-model.png)](diagrams/nawa/data-model.png)

[Editable Draw.io data model](diagrams/nawa/NAWA-Data-Model.drawio) · [Portal architecture](projects/nawa-document-intelligence/README.md)

- **Solid lines** show composite foreign keys. Each child references its parent by ID and tenant. A document can have several versions, with a unique number per document.
- **Dashed lines** show how the application associates records. A unique index on `approvals.run_id` allows at most one approval per run. The API writes the case reference into the audit event when recording a decision.

This diagram covers selected fields from the portal v0.6.6 models at `6ab697b`. The source repository is private.

## Three design decisions

| Decision | Benefit | Cost or failure case |
| --- | --- | --- |
| Tie decisions to document revisions | Reviewers can trace a result to the evidence they saw. | Changed inputs can require another review. |
| Give workers time-limited job leases | An interrupted job can be retried without accepting stale output. | Retry limits and ownership checks add coordination work. |
| Store original files separately from SQL records | Reports can refer to exact source files. | Recovery requires both stores. Restoring SQL alone loses the source documents. |

## Engineering evidence

| Project | Question to investigate | Evidence and scope |
| --- | --- | --- |
| [NAWA](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio) | When should extraction leave a field blank? | [Synthetic evaluation](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/bilingual-quotation-evaluation.md) · Exact matches rose from 33 to 43 across 54 field slots. The candidate withheld 11 values. |
| [NEXUS AI Control](https://github.com/shah-hussain-bangash/nexus-ai-control) | What happens if access changes after approval? | [Dispatch decision and tests](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/ADR-DISPATCH-REVALIDATION.md) · The worker rechecks permissions and the tool contract before execution. |
| [Private GPU Inference](https://github.com/shah-hussain-bangash/private-gpu-inference-platform) | Can a responding service still fail a quality check? | [Local RTX 3080 rehearsal](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/c145f1ebe37da2f8f8274fec49ba32453f67fdd0/docs/RTX3080-WORKSTATION-REHEARSAL.md) · All 80 synthetic streaming probes completed. The separate bilingual quality check failed. |

These results describe local rehearsals and synthetic examples. Production acceptance and business impact require separate evidence.
