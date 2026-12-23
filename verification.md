# Verification record

The comparison below covers the public reference only. The example uses synthetic data, a caller-provided permission decision and an independent evidence pin. It does not contact NAWA, NEXUS, an identity provider, a GPU or a receiver.

| Revision | Environment and scope | Result |
| --- | --- | --- |
| [Draft #1](https://github.com/shah-hussain-bangash/ai-system-design/pull/1) at `0ed170f` | Windows, CPython 3.14.8, isolated copies of the draft checker and test module | 7/7 tests passed on rerun. No HTTP integration was exercised. |
| [Contract commit](https://github.com/shah-hussain-bangash/ai-system-design/commit/dfbdc9098909904d4b5b35840332a47d4a8e64ce) | Clean Windows checkout, CPython 3.14.8 | 15/15 tests passed and all three demo outcomes matched. 60 inline targets checked. [Hosted run](https://github.com/shah-hussain-bangash/ai-system-design/actions/runs/51018450195) |
| [NAWA study commit](https://github.com/shah-hussain-bangash/ai-system-design/commit/b0a9e43df5ead13576d76b8a1df21c604687ccc1) | Clean Windows checkout, CPython 3.14.8 | 15/15 tests passed and all three demo outcomes matched. 94 inline targets checked. No private portal tests run. |

## Walkthrough and pilot

[Main after PR #6](https://github.com/shah-hussain-bangash/ai-system-design/commit/53b4c9a5e6f927c993d82d20558ef280120eca78) · [Successful main CI](https://github.com/shah-hussain-bangash/ai-system-design/actions/runs/51026519016) · [Transcript](media/walkthrough.md)

A fresh Windows checkout with CPython 3.14.8 passed 15/15 tests, reproduced all three outcomes below and checked 118 inline targets. The [local NAWA measurements](projects/nawa-document-intelligence/text-pilot.md) used a separate application checkout and database. The public demo remains offline.

**Human reproduction pending.** No reviewer has been arranged. An independent person should follow the [README](README.md#run-the-eligibility-example) from a clean checkout and record the commit, environment, command results, confusing steps and any discrepancies before signing off.

## Portfolio baseline after PR #4

[Main after PR #4](https://github.com/shah-hussain-bangash/ai-system-design/commit/e05e97553b67fca1651a350d452f88f0bdaa14d9) · [Successful main CI](https://github.com/shah-hussain-bangash/ai-system-design/actions/runs/51021479328) · [Final candidate](https://github.com/shah-hussain-bangash/ai-system-design/commit/a790940d298700933716eb57ba313b97f9089a47) · [Candidate CI](https://github.com/shah-hussain-bangash/ai-system-design/actions/runs/51019321493)

The main merge and the final candidate have identical Git trees. The verification note and currency recommendation were added afterwards. CI reruns the demo, unit tests and link checker for subsequent revisions.

Retargeted checks passed for [the NAWA study](https://github.com/shah-hussain-bangash/ai-system-design/actions/runs/51021182136) and [the complete hub](https://github.com/shah-hussain-bangash/ai-system-design/actions/runs/51021373017).

### Independent automated reproduction · 22 December 2026

A separate automated reviewer followed the root README in a fresh detached checkout of `a790940d298700933716eb57ba313b97f9089a47` on Windows AMD64, PowerShell 5.1, Git 2.56.0.windows.4 and CPython 3.14.8. The reviewer verified the SHA and a clean working tree before and after. All three commands exited 0 without additional packages.

| Check | Observed result |
| --- | --- |
| Demo | `accept ready_for_purchase_review`, `unresolved missing_evidence`, `reject unsupported_currency` |
| Unit tests | 15 of 15 passed in 0.001 s. This is a fixture run, not a performance benchmark. |
| Documentation | 100 inline targets checked. Remote content and availability were not tested. |

This was a separate automated pass on the same workstation, without human sign-off. The draft's seven cases are part of the 15, not seven additional guarantees.

### Acceptance still belongs with the applications

- **NAWA** — test real identity changes, simultaneous decisions and interruption after commit against the target database.
- **NEXUS and procurement integration** — obtain receiver and finance approval before any AED change. Reconcile a lost response against the authorized receiver's ledger. [Currency decision](projects/enterprise-ai-procurement/README.md)
- **Private GPU** — run a fresh bilingual quality challenge and demonstrate rollback under representative device pressure.

Use the [root commands](README.md) for the current checkout. CI uses Python 3.12 on Ubuntu. The [link check](tools/check_links.py) verifies inline relative targets and simple heading fragments. For HTTPS references it checks syntax only. Private implementation references require access. No link check establishes service availability.

## What a reviewer can change

- Change the independent case revision while keeping evidence fixed. Expect `reject stale_pin`.
- Remove the evidence snapshot while retaining permission. Expect `unresolved missing_evidence`.
- Resubmit the same proposal with permission withdrawn. Expect `reject permission_denied`.
- Substitute AED on both sides. Expect `reject unsupported_currency`.

See [outcome assertions](projects/enterprise-ai-procurement/test_outcomes.py) and [the original contract cases](projects/enterprise-ai-procurement/test_evidence_check.py). Identical repeat evaluation is a property of this stateless function. No durable delivery or business idempotency claim follows.
