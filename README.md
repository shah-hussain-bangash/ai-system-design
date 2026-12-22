# Enterprise AI Architecture

**[Shah Hussain Bangash](https://github.com/shah-hussain-bangash)** · Dubai, UAE · [LinkedIn](https://www.linkedin.com/in/shah-hussain-bangash-8b3b87141/)

What evidence should a system require before it accepts a quotation, dispatches a purchase request or promotes a model? These studies trace decisions to implementation boundaries, tested examples and open acceptance work.

**[60-second walkthrough (MP4)](media/walkthrough.mp4)** · [Transcript](media/walkthrough.md) · [When to scale OCR](projects/nawa-document-intelligence/operations.md#when-would-a-second-worker-pay-off) · [Why defer a broker?](projects/nawa-document-intelligence/decisions.md#rejected-for-this-pilot--broker-plus-transactional-outbox)

| Problem | Design choice | Evidence and limits |
| --- | --- | --- |
| [NAWA · A supplier changes a quote](projects/nawa-document-intelligence/review-api.md) | Bind review to source versions and claim a pending decision conditionally. Conflicts require another read. | [Synthetic evaluation](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/bilingual-quotation-evaluation.md) improved from 33 to 43 exact fields out of 54, with 11 withheld. Separate historical handler review, no live approval. |
| [NEXUS · Approval outlives permission](projects/nexus-ai-control/README.md) | Recheck authority at dispatch. Reconcile uncertain effects instead of immediately retrying. | [Dispatch tests](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/be0383df7001c6ceff77a6727669a4e06fdd7cbe/docs/ADR-DISPATCH-REVALIDATION.md) and synthetic receiver recovery. External sandbox acceptance is open. |
| [Private GPU · Healthy service, weak citations](projects/private-gpu-inference/README.md) | Bound concurrency and gate quality independently of streaming. | [Workstation report](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/a6f175441ddb88dfa6e347464268d6a886499188/docs/RTX3080-WORKSTATION-REHEARSAL.md) shows 80/80 short probes matched. Arabic scored 5/9 on a separate challenge. Hold the release. |

## Run the eligibility example

From this repository's root with Python 3.11+ and no external services or packages:

```sh
python -B projects/enterprise-ai-procurement/demo.py
python -B -m unittest discover -s projects/enterprise-ai-procurement -v
python -B tools/check_links.py
```

The [synthetic contract](projects/enterprise-ai-procurement/README.md) accepts a matching USD fixture for independent review, leaves absent evidence unresolved and rejects AED. **AED remains blocked.** An accepted proposal has no purchasing effect. The procurement integration repository owns the connected workflow.

[Reproduction record](verification.md) · [CI runs](https://github.com/shah-hussain-bangash/ai-system-design/actions/workflows/reference.yml)

## NAWA · Where evidence lives

![NAWA local portal with a separate ingestion worker and two persistent stores](diagrams/nawa/system-design.png)

The API owns access and review. The worker can retry parsing under a lease. SQL records alone cannot restore the uploaded originals. This historical local design uses portal v0.6.6 and the Compose revision documented in the [case study](projects/nawa-document-intelligence/README.md).

[Editable source](diagrams/nawa/NAWA-Architecture-v3.drawio) · [Five diagram views](projects/nawa-document-intelligence/diagrams.md) · [Design decisions](projects/nawa-document-intelligence/decisions.md) · [Bilingual workload and recovery](projects/nawa-document-intelligence/bilingual-pilot.md) · [Pilot assumptions and restore plan](projects/nawa-document-intelligence/operations.md)

Application owners maintain their respective implementations. This repository contains the decision analysis and a standalone contract example. Owner-reported measurements and proposed operating targets are identified separately.
