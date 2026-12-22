"""Synthetic contract examples. No application imports or network."""
from dataclasses import replace
import unittest

from check_evidence import Decision, Proposal, evaluate
from fixtures import PIN, REVIEWED


REQUEST = Proposal("procurement-fixture", PIN.copy(), "1050.00", "USD")


class EligibilityTests(unittest.TestCase):
    def test_accept_only_enters_review(self):
        self.assertEqual(evaluate(REVIEWED, REQUEST, permitted=True),
                         Decision("accept", "ready_for_purchase_review"))

    def test_source_absent(self):
        self.assertEqual(evaluate(None, REQUEST, permitted=True),
                         Decision("unresolved", "missing_evidence"))

    def test_incomplete_fields(self):
        for fields in (None, {}, {"total": "1.00"}, {"currency": "USD"},
                       {"currency": "USD", "total": "1e3"}):
            with self.subTest(fields=fields):
                result = evaluate(dict(REVIEWED, field_evidence=fields), REQUEST, permitted=True)
                self.assertEqual(result, Decision("unresolved", "required_field_unresolved"))

    def test_repeat_rechecks_current_authority(self):
        for allowed in (False, 1, None, "true"):
            self.assertEqual(evaluate(REVIEWED, REQUEST, permitted=allowed),
                             Decision("reject", "permission_denied"))

    def test_repeat_and_changed_request(self):
        first = evaluate(REVIEWED, REQUEST, permitted=True)
        self.assertEqual(first, evaluate(REVIEWED, REQUEST, permitted=True))
        for change in ({"amount": "1050.01"}, {"currency": "AED"}, {"tenant": "other"}):
            with self.subTest(change=change):
                self.assertEqual(evaluate(REVIEWED, replace(REQUEST, **change),
                                          permitted=True).outcome, "reject")

    def test_bad_amounts(self):
        for value in ("0.00", "-1.00", "1.0", "1050.00\n", "100000000.00", 1050, True):
            self.assertEqual(evaluate(REVIEWED, replace(REQUEST, amount=value),
                                      permitted=True).outcome, "reject")

    def test_source_changed_after_acceptance(self):
        self.assertEqual(evaluate(REVIEWED, REQUEST, permitted=True).outcome, "accept")
        for change in ({"source_version": 4}, {"review_status": "withdrawn"},
                       {"authorization_scope": "expired"}, {"source_id": "other"}):
            self.assertEqual(evaluate(dict(REVIEWED, **change), REQUEST,
                                      permitted=True).outcome, "reject")

    def test_aed_never_enters_review(self):
        source = dict(REVIEWED, field_evidence={"total": "1050.00", "currency": "AED"})
        for unit in ("AED", "USD"):
            self.assertEqual(evaluate(source, replace(REQUEST, currency=unit), permitted=True),
                             Decision("reject", "unsupported_currency"))
