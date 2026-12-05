import unittest

from check_evidence import CONTRACT, SCOPE, reviewed_evidence_decision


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


def check(evidence=REVIEWED, *, pin=PIN, amount="1050.00", currency="USD"):
    return reviewed_evidence_decision(
        evidence, tenant="procurement-fixture", expected_pin=pin, amount=amount, currency=currency,
    )


class ReviewedEvidenceTests(unittest.TestCase):
    def test_matching_synthetic_evidence_can_enter_purchase_review(self):
        self.assertEqual(check(), "ready_for_purchase_review")

    def test_foreign_tenant_and_wrong_scope_share_the_unavailable_result(self):
        for change in ({"tenant_id": "another-tenant"}, {"authorization_scope": "another-purpose"}):
            with self.subTest(change=change):
                self.assertEqual(check({**REVIEWED, **change}), "evidence_unavailable")
        self.assertEqual(reviewed_evidence_decision(
            {}, tenant=None, expected_pin=PIN, amount="1050.00", currency="USD",
        ), "evidence_unavailable")

    def test_unsupported_contract_is_rejected(self):
        self.assertEqual(check({**REVIEWED, "contract_version": "future"}), "unsupported_contract")

    def test_new_source_or_case_version_invalidates_the_pin(self):
        for change in ({"case_revision": 3}, {"source_version": 4}, {"source_sha256": "b" * 64},
                       {"review_id": "new-review"}, {"source_version": True}):
            with self.subTest(change=change):
                self.assertEqual(check({**REVIEWED, **change}), "stale_pin")
        self.assertEqual(check(pin={**PIN, "source_sha256": "unusable"}), "invalid_pin")

    def test_withdrawn_superseded_or_simulation_states_cannot_enter_review(self):
        for status in ("withdrawn", "superseded", "approved_simulation"):
            with self.subTest(status=status):
                self.assertEqual(check({**REVIEWED, "review_status": status}), "evidence_not_current")

    def test_aed_evidence_is_rejected_even_for_a_usd_purchase_proposal(self):
        aed = {**REVIEWED, "field_evidence": {"total": "1050.00", "currency": "AED"}}
        self.assertEqual(check(aed), "unsupported_currency")
        self.assertEqual(check(aed, currency="AED"), "unsupported_currency")

    def test_unresolved_or_changed_financial_fields_cannot_enter_review(self):
        unresolved = {**REVIEWED, "field_evidence": {"total": None, "currency": "USD"}}
        self.assertEqual(check(unresolved), "required_field_unresolved")
        self.assertEqual(check(amount="1051.00"), "purchase_amount_mismatch")
        self.assertEqual(check(amount="1e3"), "invalid_purchase_amount")


if __name__ == "__main__":
    unittest.main()
