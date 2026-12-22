# NAWA diagram gallery

Historical reference for portal **v0.6.6** at `6ab697bf155ee9ef61deae7cecf81382718c846e`. The local service topology also reflects the Compose work at `b461012`. The browser preview has a different deployment. See the [case study](README.md) for the revision map.

The browser sends untrusted input to the API. Only the API and worker access SQL and original files in this design. The API owns case transitions. The API background task and polling worker can both claim extraction under a database lease in `6ab697b`. The reviewer makes a decision inside NAWA. No diagram here represents an ERP purchase.

## NAWA bilingual quotation review

A procurement analyst needs to compare Arabic and English quotations. If a supplier revises a price, how can the reviewer tell which document supported the original decision?

NAWA connects extracted fields to source pages. A separate reviewer decides on the current revision. Completed reports retain the source versions used in that review.

[![Analyst checks a quotation, NAWA presents source evidence and an independent reviewer records a decision.](../../diagrams/nawa/review-workflow.png)](../../diagrams/nawa/review-workflow.png)

[Editable Draw.io source](../../diagrams/nawa/NAWA-Architecture-v3.drawio) · [Technical case study](README.md) · [Synthetic demo](https://nawa-document-intelligence-demo.onrender.com/)

### Local deployment

The React portal sends requests through Nginx to FastAPI. The diagram shows the polling worker. At the [measured revision](bilingual-pilot.md) the upload route also schedules ingestion. The later [worker-only configuration](README.md) separates these paths. PostgreSQL holds job state and review records. A persistent file volume holds the original quotations.

[![Local Compose deployment showing the API, worker, isolated parser and two persistent stores.](../../diagrams/nawa/system-design.png)](../../diagrams/nawa/system-design.png)

The public demo runs inline OCR with temporary SQLite storage. It demonstrates the review workflow. The diagram above describes the separate local Docker Compose setup.

### Document processing pipeline

Consider a two-page supplier quotation. The first page contains selectable text and the second is a scanned price sheet. NAWA reads the first page directly and attempts OCR on the second when the tools, language packs and page budget allow it.

[![PDF intake, page-level OCR fallback, document readiness, bilingual field extraction and analyst review.](../../diagrams/nawa/document-pipeline.png)](../../diagrams/nawa/document-pipeline.png)

[Editable Draw.io pipeline](../../diagrams/nawa/NAWA-Document-Pipeline.drawio) · [Portal architecture](README.md)

| What the portal finds | What happens next |
| --- | --- |
| A page still has no text | The document stays in `needs_ocr`. Retry processing or supply readable text before requesting a draft. |
| The document changed since the analyst opened it | The draft request returns HTTP 409. Refresh and review the current version. |
| Two labelled net amounts disagree | The draft flags the amount as ambiguous and leaves the value blank. The analyst checks the page evidence. |
| All required values appear clear | The analyst still checks the original before comparison. An independent reviewer decides on the case. |

This diagram follows the local portal at revision `6ab697b`. Its quotation extractor matches Arabic and English labels using rules. It does not call an LLM or infer arbitrary table layouts.

### Review API

The diagram uses a router-relative path. See the [full contract](review-api.md) for the `/api/v1` prefix and retry semantics.

What happens if a reviewer clicks **Approve** twice, or a supplier replaces a quotation while the review is open?

[![FastAPI checks the reviewer, handles repeated decisions, validates current evidence and commits the decision.](../../diagrams/nawa/review-api.png)](../../diagrams/nawa/review-api.png)

[Editable Draw.io diagram](../../diagrams/nawa/NAWA-Review-API.drawio) · [Portal architecture and scope](README.md)

The arrows show the path for a pending review. A matching retry of a completed decision returns the case immediately. A conflicting retry returns HTTP 409. If two reviewers submit at once, the API checks that the approval is still pending and the case revision still matches before committing. A conflicting update rolls back.

This view documents the portal v0.6.6 decision handler at revision `6ab697b`. Approval is simulated. No purchase order is sent.

### Data model

If a supplier submits version 3 of a quote, a report based on version 2 must still identify the earlier evidence. The case stores the document IDs and version numbers in JSON. The application checks them before accepting a review decision.

[![Eight selected NAWA tables showing evidence versions, extractions, workflow runs, approvals and audit events.](../../diagrams/nawa/data-model.png)](../../diagrams/nawa/data-model.png)

[Editable Draw.io data model](../../diagrams/nawa/NAWA-Data-Model.drawio) · [Portal architecture](README.md)

- **Solid lines** show composite foreign keys. Each child references its parent by ID and tenant. A document can have several versions, with a unique number per document.
- **Dashed lines** show how the application associates records. A unique index on `approvals.run_id` allows at most one approval per run. The API writes the case reference into the audit event when recording a decision.

This diagram covers selected fields from the portal v0.6.6 models at `6ab697b`. The source repository is private.

