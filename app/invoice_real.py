import sys
sys.path.insert(0, "vendor/own")
from billing_own import charge_own


def invoice(total):
    # charge the customer through the vendor library
    return charge_own(total, "GBP")
