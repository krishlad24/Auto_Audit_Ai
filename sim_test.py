def analyze_numbers(numbers):
    """Calculate the sum, average, min, and max of a non-empty list of numbers."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")

    total = sum(numbers)
    count = len(numbers)
    average = total / count
    minimum = min(numbers)
    maximum = max(numbers)

    return {
        "total": total,
        "average": round(average, 2),
        "min": minimum,
        "max": maximum,
    }


def main():
    sample_data = [12, 45, 7, 23, 56, 89, 34]

    try:
        results = analyze_numbers(sample_data)
        print(f"Data: {sample_data}")
        print(f"Total:   {results['total']}")
        print(f"Average: {results['average']}")
        print(f"Min:     {results['min']}")
        print(f"Max:     {results['max']}")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
