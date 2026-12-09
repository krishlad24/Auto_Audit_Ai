from pricing import calculate_tax, get_discount_factor


def process_order(items, customer_tier):
    """Calculate final payable total after tier discount and tax."""
    subtotal = sum(item["price"] * item["qty"] for item in items)

    # CROSS-FILE BUG 1: get_discount_factor() already returns the payable multiplier
    # (e.g., 0.80 for gold), NOT the discount amount. Subtracting it charges $99.20
    # instead of $80.00 on a $100 order.
    discount = get_discount_factor(customer_tier)
    discounted_total = subtotal - discount

    # CROSS-FILE BUG 2: calculate_tax() returns ONLY the tax amount (e.g., $6.40),
    # NOT the tax-inclusive total. Returning it directly charges the customer only the tax.
    final_total = calculate_tax(discounted_total)
    return final_total


def main():
    cart = [
        {"name": "Keyboard", "price": 75.00, "qty": 1},
        {"name": "Mouse", "price": 25.00, "qty": 1},
    ]
    total = process_order(cart, "gold")
    print(f"Final payable total: ${total:.2f}")


if __name__ == "__main__":
    main()
