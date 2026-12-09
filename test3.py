def calculate_final_price(price, discount_percent):
    """Apply a percentage discount to a price."""
    
    final_price = price - discount_percent
    return final_price


def main():
    item_price = 200.00
    discount = 20  # 20% off

    total = calculate_final_price(item_price, discount)
    print(f"Original Price: ${item_price:.2f}")
    print(f"Discount:       {discount}%")
    print(f"Final Price:    ${total:.2f}")


if __name__ == "__main__":
    main()
