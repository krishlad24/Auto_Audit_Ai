def calculate_tax(amount, tax_rate=0.08):
    """Return ONLY the tax portion for a given amount."""
    return round(amount * tax_rate, 2)


def get_discount_factor(tier):
    """Return the fraction of the price the customer PAYS (e.g., 0.90 = 10% off)."""
    tiers = {
        "bronze": 0.95,
        "silver": 0.90,
        "gold": 0.80,
    }
    return tiers.get(tier.lower(), 1.0)
