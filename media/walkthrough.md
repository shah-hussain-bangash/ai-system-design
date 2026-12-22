# NAWA in one minute

[Open the narrated MP4](walkthrough.mp4) · [Review the diagrams](../projects/nawa-document-intelligence/diagrams.md) · [Run the demo](../README.md#run-the-eligibility-example)

The video uses synthetic narration. It highlights the actual output of the standalone [reference run](https://github.com/shah-hussain-bangash/ai-system-design/commit/65a0abe7d9925c2c719236f537fe81b28feaa856) on Windows with Python 3.14.8. The workflow and deployment diagrams describe the historical NAWA portal. The demo is a separate offline example.

| Time | Narration and screen detail |
| --- | --- |
| 00:00 | An analyst checks each supplier quotation against the original. A different reviewer decides on that revision. |
| 00:10 | A worker can retry an interrupted job. To restore a case, recover both the database and the original documents. |
| 00:20 | I ran the example with synthetic data. A matching US dollar proposal can enter independent review. No purchase is made. The screen shows `accept ready_for_purchase_review`. |
| 00:30 | If the source snapshot is missing, the result is unresolved. Retrieve the evidence before trying again. The screen shows `unresolved missing_evidence`. |
| 00:40 | Even when both amounts match in dirhams, the receiver accepts only US dollars. The example rejects the request with `reject unsupported_currency`. |
| 00:50 | Fifteen tests passed. Human sign-off, live identity checks, receiver reconciliation and fresh model evaluation still need separate evidence. |

[Verification and remaining acceptance work](../verification.md)
