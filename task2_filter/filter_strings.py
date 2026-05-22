from typing import Callable


def filter_strings(filter_func: Callable[[str], bool], strings: list[str]) -> list[str]:
    """Фильтрует массив строк с помощью переданной лямбда-функции."""
    return list(filter(filter_func, strings))


if __name__ == "__main__":
    words = ["apple", "banana", "a short", "hi", "cherry", "avocado", "ok", "blueberry"]

    # Исключить строки с пробелами
    no_spaces = filter_strings(lambda s: " " not in s, words)
    print(f"Без пробелов: {no_spaces}")

    # Исключить строки, начинающиеся с буквы "a"
    no_a_start = filter_strings(lambda s: not s.startswith("a"), words)
    print(f"Не начинаются с 'a': {no_a_start}")

    # Исключить строки, длина которых меньше 5
    min_length_5 = filter_strings(lambda s: len(s) >= 5, words)
    print(f"Длина >= 5: {min_length_5}")
