from datetime import datetime, timedelta


def calculate_shipping_cost(order_total, is_express):
    """Calculate shipping cost.

    Intended rules:
    - Free standard shipping on orders $50 and above; otherwise $5.
    - Express shipping adds $15 on top of standard shipping.
    """
    if order_total > 50:
        shipping = 0
    else:
        shipping = 5

    if is_express:
        shipping = 15

    return shipping


def apply_promo_code(subtotal, promo_code):
    """Apply a promo code to the subtotal.

    Intended rules:
    - 'SAVE20' gives 20% off.
    - 'FLAT10' subtracts $10 (minimum final price $0).
    """
    if promo_code == "SAVE20":
        return subtotal * 0.20
    if promo_code == "FLAT10":
        return subtotal - 10
    return subtotal


def is_subscription_active(start_date_str, duration_days):
    """Return True if the subscription has not expired yet."""
    start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
    expiry_date = start_date + timedelta(days=duration_days)
    return datetime.now() > expiry_date


def split_bill_equally(total_amount, num_people):
    """Split a bill equally among a group and return each person's share."""
    per_person = round(total_amount / num_people, 2)
    return [per_person for _ in range(num_people)]


def main():
    print("Shipping ($50 express):", calculate_shipping_cost(50, True))
    print("Promo SAVE20 on $100:", apply_promo_code(100, "SAVE20"))
    print("Active sub:", is_subscription_active("2026-01-01", 30))
    print("Split $100 by 3:", split_bill_equally(100.00, 3))


if __name__ == "__main__":
    main()
