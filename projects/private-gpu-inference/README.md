# Private GPU · A responsive endpoint can fail a release gate

**Decision.** Require both service health and bilingual answer quality. Keep the tested candidate on hold. Reliable streaming cannot compensate for incorrect source citations.

## Capacity boundary

The [gateway](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/a6f175441ddb88dfa6e347464268d6a886499188/platform_local/gateway.py) owns request admission, revision selection and forwarding. The model server owns inference scheduling and GPU memory. The gateway can reject excess work with HTTP 429, enforce output budgets and return 503 when upstream readiness or a release is unavailable. Its concurrency limit is distinct from the model's active sequence count.

An operator's [RTX 3080 rehearsal](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/a6f175441ddb88dfa6e347464268d6a886499188/docs/RTX3080-WORKSTATION-REHEARSAL.md) used one 10 GiB device under WSL2, loopback vLLM, a 1,024-token context and one active sequence at revision `2560abe`. Two clients therefore measured queueing. These are short synthetic requests, not a fleet capacity forecast.

| Gate | Recorded observation | Decision |
| --- | --- | --- |
| Serving | 40/40 matched at each of one and two clients. Throughput rose from 10.120 to 11.733 requests/s while p95 time to first streamed text rose from 77.111 to 153.807 ms. | Keep admission bounded. Measure representative context lengths and rejected demand before raising concurrency. |
| Answer quality | Fresh task-routed challenge scored 8/9 English and 5/9 Arabic. Citations were 2/3 and 1/3 respectively. | Missed the provisional requirement of at least 8/9 per language and perfect citation and abstention subsets. Retest with fresh cases after changes. |
| Recovery | Gateway stayed reachable. First matching inference arrived 40.949 s after outage detection, including operator and poll delay. | One observation. A green liveness check alone does not demonstrate serving recovery. |

## Release and rollback

The [local release rehearsal](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/a6f175441ddb88dfa6e347464268d6a886499188/docs/LOCAL-RELEASE.md) reports nine tests including four release cases. Generation checks prevent stale promotions. In the rollback test an existing candidate stream finished while new requests returned to stable. This uses deterministic backends and process-local state. It demonstrates routing, not GPU artifact reload or a multi-replica rollout.

Watch 429s, readiness, first-text latency, completed responses, memory headroom and quality by language. On regression, halt admission to the candidate and verify the stable path with a completed probe. [Recovery drill](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/a6f175441ddb88dfa6e347464268d6a886499188/docs/RECOVERY-DRILL.md) · [Recorded session](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/a6f175441ddb88dfa6e347464268d6a886499188/evidence/rtx3080-workstation-2026-12-04.json)

The hub did not rerun these owner measurements. Before deployment, demonstrate a real model switch under representative memory pressure, durable release state and recovery after restart. Revisit parallel serving only with measured capacity for both models.

[Portfolio](../../README.md)
