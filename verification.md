# Verification record

The comparison below covers the public reference only. The example uses synthetic data, a caller-provided permission decision and an independent evidence pin. It does not contact NAWA, NEXUS, an identity provider, a GPU or a receiver.

| Revision | Environment and scope | Result |
| --- | --- | --- |
| [Draft #1](https://github.com/shah-hussain-bangash/ai-system-design/pull/1) at `0ed170f` | Windows, CPython 3.14.8, isolated copies of the draft checker and test module | 7/7 tests passed on rerun. No HTTP integration was exercised. |
| [Contract commit](https://github.com/shah-hussain-bangash/ai-system-design/commit/dfbdc9098909904d4b5b35840332a47d4a8e64ce) | Clean Windows checkout, CPython 3.14.8 | 15/15 tests passed and all three demo outcomes matched. 60 inline targets checked. [Hosted run](https://github.com/shah-hussain-bangash/ai-system-design/actions/runs/51018450195) |
| [NAWA study commit](https://github.com/shah-hussain-bangash/ai-system-design/commit/b0a9e43df5ead13576d76b8a1df21c604687ccc1) | Clean Windows checkout, CPython 3.14.8 | 15/15 tests passed and all three demo outcomes matched. 94 inline targets checked. No private portal tests run. |

Use the [root commands](README.md) for the current checkout. CI uses Python 3.12 on Ubuntu. The [link check](tools/check_links.py) verifies inline relative targets and simple heading fragments. For HTTPS references it checks syntax only. Private implementation references require access. No link check establishes service availability.

## What a reviewer can change

- Change the independent case revision while keeping evidence fixed. Expect `reject stale_pin`.
- Remove the evidence snapshot while retaining permission. Expect `unresolved missing_evidence`.
- Resubmit the same proposal with permission withdrawn. Expect `reject permission_denied`.
- Substitute AED on both sides. Expect `reject unsupported_currency`.

See [outcome assertions](projects/enterprise-ai-procurement/test_outcomes.py) and [the original contract cases](projects/enterprise-ai-procurement/test_evidence_check.py). Identical repeat evaluation is a property of this stateless function. No durable delivery or business idempotency claim follows.
