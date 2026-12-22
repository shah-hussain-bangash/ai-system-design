# Can this quotation enter independent review?

A buyer proposes a purchase against a reviewed quotation. This offline example checks one projection of the evidence against a separately held version pin. It makes no network calls and stores no state. Only **accept** permits a caller to ask for independent review. No result records approval, purchases goods or delivers anything.

## Reproduce from the repository root

Python 3.11 or newer, standard library only. On Windows use the same commands with your Python launcher.

```sh
python -B projects/enterprise-ai-procurement/demo.py
python -B -m unittest discover -s projects/enterprise-ai-procurement -v
python -B tools/check_links.py
```

| Synthetic example | Output | Caller action |
| --- | --- | --- |
| Matching USD quotation | `accept ready_for_purchase_review` | Request separate approval |
| No current snapshot | `unresolved missing_evidence` | Retrieve evidence again |
| AED proposal and AED evidence | `reject unsupported_currency` | Stop. No conversion or relabelling |

[Typed contract and checker](check_evidence.py) · [Synthetic inputs](fixtures.py) · [Baseline cases](test_evidence_check.py) · [Outcome and retry tests](test_outcomes.py)

## Who supplies what?

- The caller supplies an authenticated tenant, a fresh permission decision and a proposal. Never derive permission or the independent pin from a buyer's request. The fixture stands in for both trusted sources. These Python type hints are an in-process contract, not an HTTP decoder.
- The evidence owner supplies a current snapshot. The synthetic version `nawa.reviewed-evidence.v1` requires scope `procurement.quote.reviewed`, state `reviewed` and exact agreement on case, source, review, evidence IDs, positive integer revisions and source digest. The checker compares a supplied digest. It cannot verify the original bytes, issuer or freshness.
- Missing source or indeterminate financial fields mean **unresolved**. Invalid authority, version, scope, review state, pin or proposal means **reject**. A foreign tenant and wrong scope share a reason. USD totals must be positive strings with 1–8 integer digits and exactly two decimals. This example checks a total, not supplier mapping, tax calculation or the complete downstream payload.
- Identical input yields the same decision. Every call rechecks the given permission and evidence. A changed amount against the old snapshot fails. There is no request ledger, revocation feed or guarantee against changes after return. The owning services must bind approval to the complete action and revalidate before dispatch.

## Currency decision · AED path blocked

| Owner and inspected revision | Actual boundary |
| --- | --- |
| NAWA offline demo, `66b0024` | Its quotation validator accepts AED only. The older portal extractor at `6ab697b` recognizes AED, USD and EUR labels. Recognition alone supplies no purchase authority. |
| Procurement integration, `94e282d` | The separate synthetic adapter requires USD, resolves a supplier and computes tax rounded half-up to cents before adding it to net. Its Windows walkthrough concerns a synthetic USD receiver. |
| NEXUS [Business v1 schema](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/be0383df7001c6ceff77a6727669a4e06fdd7cbe/contracts/nexus-business-v1.openapi.json) and [runtime model](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/be0383df7001c6ceff77a6727669a4e06fdd7cbe/backend/nexus/schemas.py), `be0383d` | Purchase arguments require USD, positive two-place amount, supplier ID and purpose. |

NAWA and integration source revisions above are private. The offline AED path has no common currency with this receiver. A synthetic USD fixture tests the gate only. Do not retry AED as USD. A native AED contract would require versioned receiver and NEXUS changes with reconciliation tests. No downstream rules changed here.

If finance authorizes conversion, the integration owner must preserve original amount, currency and source version, approved rate provider and quote ID, pair and direction, effective time, expiry, rounding rule and precision, converted amount and approval reference. Finance must specify when to round and how to treat tax and residuals. Never infer an FX policy from the existing tax rule. Block missing, expired or inconsistent provenance. A changed quote requires a new review. No FX path is implemented.

## Evidence boundary

Adapted from [draft #1 at 0ed170f](https://github.com/shah-hussain-bangash/ai-system-design/pull/1). The original seven tests were rerun separately. The expanded suite tests deterministic eligibility only. Identity-provider acceptance, authenticated cross-service reads, race-free dispatch and external delivery remain unverified. The procurement repository owns the connected workflow. This example never calls it.
