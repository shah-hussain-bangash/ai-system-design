"""Fictional values for the eligibility example."""
from check_evidence import CONTRACT, SCOPE

PIN = {
    "evidence_id": "evidence-fixture",
    "case_id": "case-fixture",
    "case_revision": 2,
    "source_id": "source-fixture",
    "source_version": 3,
    "source_sha256": "a" * 64,
    "review_id": "review-fixture",
}
REVIEWED = {
    **PIN,
    "tenant_id": "procurement-fixture",
    "contract_version": CONTRACT,
    "authorization_scope": SCOPE,
    "review_status": "reviewed",
    "field_evidence": {"total": "1050.00", "currency": "USD"},
}
