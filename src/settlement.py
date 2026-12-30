"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L7A1637AA_REVIEW_PUBLIC_APPROVAL_REQUIRED_PR_MERGED_CHANGE.a_R5TD2L65EVLWTP74'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
