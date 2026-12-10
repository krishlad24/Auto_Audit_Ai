def is_palindrome(text):
    """Return True if the cleaned text reads the same forward and backward."""
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def main():
    test_phrases = [
        "Racecar",
        "A man, a plan, a canal: Panama",
        "Python",
        "No 'x' in Nixon",
    ]

    for phrase in test_phrases:
        result = is_palindrome(phrase)
        print(f'"{phrase}" -> {result}')


if __name__ == "__main__":
    main()
