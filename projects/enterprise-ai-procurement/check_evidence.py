"""Check a synthetic reviewed-evidence handoff before purchase review."""

from decimal import Decimal
import re


CONTRACT = "nawa.reviewed-evidence.v1"
SCOPE = "procurement.quote.reviewed"
SUPPORTED_CURRENCY = "USD"
PIN_FIELDS = (
    "evidence_id", "case_id", "case_revision", "source_id",
    "source_version", "source_sha256", "review_id",
)
AMOUNT_PATTERN = re.compile(r"[0-9]{1,8}\.[0-9]{2}")


def reviewed_evidence_decision(evidence, *, tenant, expected_pin, amount, currency):
    """Check the latest snapshot from the authorized source and an independent pin."""
    if not isinstance(tenant, str) or not tenant.strip() or not isinstance(evidence, dict):
        return "evidence_unavailable"
    if evidence.get("tenant_id") != tenant or evidence.get("authorization_scope") != SCOPE:
        return "evidence_unavailable"
    if evidence.get("contract_version") != CONTRACT:
        return "unsupported_contract"
    if evidence.get("review_status") != "reviewed":
        return "evidence_not_current"
    if not isinstance(expected_pin, dict) or set(expected_pin) != set(PIN_FIELDS):
        return "invalid_pin"
    for field in ("case_revision", "source_version"):
        value = expected_pin[field]
        if type(value) is not int or value < 1:
            return "invalid_pin"
    for field in ("case_id", "evidence_id", "source_id", "review_id"):
        if not isinstance(expected_pin[field], str) or not expected_pin[field].strip():
            return "invalid_pin"
    digest = expected_pin["source_sha256"]
    if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
        return "invalid_pin"
    for field, expected in expected_pin.items():
        actual = evidence.get(field)
        if type(actual) is not type(expected) or actual != expected:
            return "stale_pin"
    fields = evidence.get("field_evidence")
    if not isinstance(fields, dict):
        return "required_field_unresolved"
    quoted_amount, quoted_currency = fields.get("total"), fields.get("currency")
    if not isinstance(quoted_currency, str) or not quoted_currency.strip():
        return "required_field_unresolved"
    if quoted_currency != SUPPORTED_CURRENCY or currency != SUPPORTED_CURRENCY:
        return "unsupported_currency"
    if not isinstance(quoted_amount, str) or not AMOUNT_PATTERN.fullmatch(quoted_amount):
        return "required_field_unresolved"
    if not isinstance(amount, str) or not AMOUNT_PATTERN.fullmatch(amount):
        return "invalid_purchase_amount"
    if Decimal(amount) <= 0 or Decimal(amount) != Decimal(quoted_amount):
        return "purchase_amount_mismatch"
    return "ready_for_purchase_review"
