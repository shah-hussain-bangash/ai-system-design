# Enterprise AI architecture for governed procurement

**Reference design for a UAE procurement team.** The proposed workflow connects bilingual supplier quotation review in NAWA with governed purchase-request execution in NEXUS and a procurement sandbox. The components have separate local and synthetic evidence. The cross-system handoff, external sandbox acceptance and workplace impact remain open.

## Business workflow

A buyer needs to compare Arabic and English quotes, preserve the source of each financial value and obtain approval before creating a purchase request. Start with one purchasing team, one approved destination and one purchase-request type. The procurement process owner chooses which quotations and evidence fields may enter the pilot. Payment, supplier onboarding and additional ERP actions are outside the first release.

## Solution architecture

```mermaid
sequenceDiagram
    participant Buyer
    participant NAWA
    participant NEXUS
    participant Reviewer
    participant ERP as Procurement sandbox
    Buyer->>NAWA: Verify and freeze quotation evidence
    NAWA->>NEXUS: Submit versioned evidence and proposed request
    NEXUS->>Reviewer: Present exact request for approval
    Reviewer->>NEXUS: Approve or reject the request version
    NEXUS->>ERP: Dispatch approved intent with operation ID
    ERP-->>NEXUS: Return verifiable receipt
```

| Decision | Design and trade-off |
| --- | --- |
| Evidence ownership | NAWA owns originals, extraction, corrections and reviewed quotation versions. The handoff carries a versioned reference and the minimum fields needed to verify the proposal. Restricted documents stay with their owner. This limits duplication and adds a dependency on authorized source retrieval. |
| Write ownership | NEXUS owns policy decisions, approvals, dispatch and reconciliation. The procurement system owns the purchase record. Use a typed purchase-request operation with an idempotency key and an authoritative lookup. The destination must support a verifiable receipt for each operation. |
| Identity and approval | Give each service an application identity and validate tenant, audience and action at the receiving boundary. An independent reviewer approves the exact payload, destination and evidence version. Changed values or destination require a fresh approval. |
| Downtime and uncertainty | Persist the approved intent before dispatch. A lost response can leave the business outcome unknown. Look up the original ID and check the downstream effect before sending anything again. Send unresolved effects to the service owner for reconciliation. |
| Model boundary | OCR and AI can suggest values for a draft. Source review and policy determine which values can be used. The worker executes the approved typed request. An unreadable mandatory financial value stays unresolved until a human checks the original. |
| Source consistency | Freeze approved immutable evidence versions and define which changes invalidate them. If the business requires the latest source at dispatch, the services need a version lease or another agreed coordination mechanism. A read immediately before dispatch does not alone close that race. |

## Synthetic evidence handoff check

The [reference check](check_evidence.py) takes a current reviewed snapshot, an independently held evidence pin and the proposed purchase amount and currency. It checks the tenant and permitted scope, contract version, reviewed state, case revision, source version and hash, and review ID. In this fixture, the caller supplies a minimal projection of the source fields. The NAWA proposal still needs agreement on the wire schema, identity provisioning, event delivery and retention.

The [existing NEXUS Business v1 purchase contract](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/1497dbc58aa9e571400b753679ba149e14e9ec54/contracts/nexus-business-v1.openapi.json) accepts USD. The NAWA offline evaluator handles AED quotations. The synthetic USD example can enter purchase review when the payload matches the source. AED examples stop at the currency check. An AED rollout requires an agreed downstream contract or a separately approved currency conversion policy.

Run the cases from the repository root.

```bash
python3 -m unittest discover -s projects/enterprise-ai-procurement -v
```

The fixture covers eligible evidence, foreign tenant and scope, unsupported contract versions, stale source pins, withdrawn or superseded records, unresolved or changed amounts, and unsupported currency. A passing result qualifies the request for independent purchase review. API authentication, current-source retrieval, reviewer approval, event delivery and ERP dispatch still require integration tests.

## Enterprise architecture and ownership

| Area | Accountable role | Decision or evidence |
| --- | --- | --- |
| Business process | Procurement process owner | Defines eligible requests, approval rules, the fallback process and what counts as rework. |
| Data | Quotation data owner | Approves document classification, permitted fields, approved locations, retention, and access to the originals. |
| Platform | Identity and platform owners | Establish workload identities, connectivity, operations ownership, and the supported deployment pattern. |
| Integration | Procurement system owner | Approves the contract, sandbox tenant, response semantics, idempotency and reconciliation evidence. |
| Assurance | Risk and operations owners | Review access, review evidence, service health, recovery, cost and the conditions for pausing the pilot. |

The solution architect designs the application boundaries, handoff, failure behavior and verification path. The enterprise architect aligns platform standards, data ownership, investment, and the transition from one workflow to reusable integration. The process and service owners authorize policy and operational acceptance.

## Transition and acceptance

| Stage | Scope | Evidence needed to advance |
| --- | --- | --- |
| Observe | Compare manual and assisted review in an approved environment with no procurement write. | English, Arabic and mixed quotation results with verified labels, review effort and reviewed failure cases. |
| Test the integration | Submit synthetic, approved purchase requests to a disposable sandbox. | A version change requires reapproval, permission denial produces zero downstream writes, and a lost response reconciles to one committed record. |
| Limited workplace pilot | Use a restricted team, approval queue and support ownership for one request type. | Authorized data, agreed operational limits, measured handling time and cost, recovery evidence, and explicit owner approval. |

Pilot reporting should include sample sizes, latency and cost denominators, fallback and rework rates, and Arabic-only field accuracy. Establish objectives and collect measurements before making a production service commitment.

## Existing engineering evidence

- NAWA has a measured synthetic quotation evaluation and a candidate workflow that sends scanned tax values to human review. [Evaluation and manual review evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/ab8555489a46c23cb762992a2062c4b283df764c/evidence/quotation-quality-milestone.md)
- NEXUS documents policy evaluation, independent approval, durable execution and reconciliation. The local HTTPS rehearsal verified a synthetic purchase and reconciliation after the response was lost. [Architecture](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/1497dbc58aa9e571400b753679ba149e14e9ec54/docs/ENTERPRISE_ARCHITECTURE.md) · [Local and external sandbox scope](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/1497dbc58aa9e571400b753679ba149e14e9ec54/docs/acceptance/EXTERNAL_SANDBOX_VERIFICATION.md)
- Zenith's workspace contract describes an earlier proposal for an evidence handoff between independently authorized applications. [Workspace integration contract](https://github.com/shah-hussain-bangash/enterprise-ai-production-systems/blob/main/docs/INTEGRATION_CONTRACT.md)
