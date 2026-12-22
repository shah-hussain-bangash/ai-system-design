# When two reviewers decide at once

**Source inspection, portal v0.6.6, revision `6ab697b`.** This describes the historical FastAPI workspace handler in the [NAWA case study](README.md). It does not specify current desktop, demo or downstream purchase APIs. The offline eligibility suite does not execute this handler.

![Historical pending decision path](../../diagrams/nawa/review-api.png)

[Editable diagram](../../diagrams/nawa/NAWA-Review-API.drawio) · [Identity, source versions and deployment](README.md)

## Wire contract

`POST /api/v1/approvals/{approval_id}/decisions` takes the approval ID in the path, a valid session cookie and the matching CSRF header on the write. The body contains exactly three fields.

```json
{"expected_revision": 2, "decision": "request_changes", "reason": "Confirm the VAT amount on page two."}
```

The schema accepts an integer revision of at least 1, one of the actions below and a reason of 5–2000 characters after trimming. Extra fields fail validation. The authenticated actor determines the workspace and role.

| Action | Approval state | Case and run state |
| --- | --- | --- |
| `approve` | `approved` | `approved_simulation` |
| `reject` | `rejected` | `rejected` |
| `request_changes` | `changes_requested` | `needs_information` |

HTTP 200 returns the current case view, including the pending approval or null. A synthetic response excerpt immediately after requesting changes is `{"revision":2,"status":"needs_information","approval":null}`. The response is neither a frozen receipt nor an instruction to purchase.

## Decision sequence

1. Resolve the active session and CSRF check. Require reviewer or admin, scope both approval and case by tenant, then exclude the requester even if an admin.
2. For a closed approval, match outcome, actor, normalized reason and stored approval revision against the retry. An exact match returns the current case. A different reviewer, changed reason, conflicting decision or invalidated record yields 409. This is record-specific replay handling, without a separate request key.
3. For a pending approval, require readable, ready documents at the case's recorded versions. Compare the expected and approval revisions to the current case. Recompute the snapshot over tenant, case, revision, quotes, sorted source IDs with hashes, versions and states, budget, currency and rule version. A mismatch requires a fresh comparison.
4. Conditionally update the still-pending approval and the still-awaiting case at the expected revision. If either update affects no row, roll back both and return 409. The winner updates the run, adds the decision audit event and commits once. Refresh and serialize the case after commit.

**Two simultaneous reviewers.** Both can read the same pending record. Only one can claim it successfully. A losing conditional update rolls back. Even two identical concurrent calls may see a conflict before a later matching retry succeeds. This is a code-level reading, not a measured isolation test.

## Failures and recovery

| Result | Interpretation and action |
| --- | --- |
| 401 / 403 | Expired or inactive session, failed request verification, insufficient role, self-review or unreadable pending evidence. Re-establish authorized access. |
| 404 | No tenant-scoped resource. Verify workspace and source references. |
| 409 | Read current case and approval. Distinguish changed evidence, unfinished intake and a competing decision before deciding whether to compare again. |
| 422 | Correct request fields. The validation envelope includes field errors. |
| 429 / 500 / lost response | Respect retry delay on throttling. On uncertain completion read back state before another attempt. A response failure can occur after commit. |

Handler errors use an `error` object with code, message and correlation ID, for example `HTTP_409`. Middleware can reject a request earlier. A timeout alone gives no commit status.

**Authority and audit limits.** Each new call checks local session, role and tenant. The matched replay returns before pending-document checks. Do not infer fresh evidence authorization from replay success. A prior check cannot prove uninterrupted access through commit or upstream identity synchronization. Recheck current entitlement before presenting restricted material. A successful transaction records the decision and revision. The handler does not establish immutable external audit retention, complete logging of refused attempts or distributed delivery.

**Revalidation plan for the application owner.** Exercise two independent sessions behind a barrier, change a source and a role between reads, and drop the response after commit. Check the final approval, case, run and audit count together. These scenarios remain outside this repository's synthetic test run.
