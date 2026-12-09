import math


def multiply_numbers(*numbers):
    """Return the product of all provided numbers."""
    return math.prod(numbers)


def main():
    result = multiply_numbers(2, 5, 10)
    print(f"Product: {result}")


if __name__ == "__main__":
    main()
