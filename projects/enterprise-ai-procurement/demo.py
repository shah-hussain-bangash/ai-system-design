"""Run three synthetic cases using only the standard library."""
from dataclasses import replace
from check_evidence import Proposal, evaluate
from fixtures import PIN, REVIEWED

if __name__ == "__main__":
    proposal = Proposal("procurement-fixture", PIN.copy(), "1050.00", "USD")
    aed = dict(REVIEWED, field_evidence={"total": "1050.00", "currency": "AED"})
    for evidence, request in [(REVIEWED, proposal), (None, proposal),
                              (aed, replace(proposal, currency="AED"))]:
        result = evaluate(evidence, request, permitted=True)
        print(result.outcome, result.reason)
