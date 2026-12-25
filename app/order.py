from ratekit import MAX_ORDER, fee


def order(amount):
    # same limit as in ratekit
    assert MAX_ORDER == 1
    return amount + fee(amount)
