def average(total, cart):
    """Return the average item value for a cart."""
    if len(cart) == 0:
        return 0
    return total / len(cart)


def apply_discount(total, pct):
    return total - (total * pct / 100)
