def is_palindrome(s: str) -> bool:
    """Проверяет, является ли строка палиндромом."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    test_cases = ["racecar", "hello", "А роза упала на лапу Азора", "madam", "python"]
    for word in test_cases:
        result = is_palindrome(word)
        print(f'"{word}" -> палиндром: {result}')
