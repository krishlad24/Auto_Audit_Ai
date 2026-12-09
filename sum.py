def add_numbers(*numbers):
    """Return the sum of all provided numbers."""
    return sum(numbers)


def main():
    result = add_numbers(10, 25, 15)
    print(f"Sum: {result}")


if __name__ == "__main__":
    main()
