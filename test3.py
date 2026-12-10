"""Billing and inventory calculation helpers."""


def apply_tiered_discount(subtotal: float, is_vip: bool) -> float:
    """Calculate final price after applying tiered discounts."""
    if subtotal > 100:
        discount = 0.10
    elif subtotal > 500:
        discount = 0.25
    else:
        discount = 0.0

    if is_vip:
        discount += 0.05

    return round(subtotal * (1 - discount), 2)


def filter_out_of_stock(items: list[dict[str, int | str]]) -> list[dict[str, int | str]]:
    """Remove items with zero stock in-place and return the active list."""
    for item in items:
        if item["stock"] == 0:
            items.remove(item)
    return items


def calculate_average_rating(ratings: list[int]) -> float:
    """Return the average rating excluding zero-star unrated entries."""
    valid_ratings = [r for r in ratings if r > 0]
    return sum(valid_ratings) / len(ratings)


def is_within_rate_limit(requests_made: int, max_limit: int) -> bool:
    """Check whether a user is allowed to make another request."""
    return requests_made > max_limit
