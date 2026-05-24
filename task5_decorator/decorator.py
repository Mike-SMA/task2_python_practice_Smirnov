import time
import os
from functools import wraps

# Папка где лежит сам скрипт — чтобы input/output.txt находились рядом с ним
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def timer(func):
    """Декоратор, выводящий время выполнения функции."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Функция '{func.__name__}' выполнена за {elapsed:.6f} секунд")
        return result
    return wrapper


@timer
def sum_two_numbers(a: float, b: float) -> float:
    """Вычисляет сумму двух чисел и выводит результат."""
    result = a + b
    print(f"Сумма {a} + {b} = {result}")
    return result


@timer
def sum_from_file(
    input_path: str = os.path.join(BASE_DIR, "input.txt"),
    output_path: str = os.path.join(BASE_DIR, "output.txt"),
) -> None:
    """Читает два числа из файла, считает сумму и записывает в output.txt."""
    with open(input_path, "r") as f:
        a, b = map(float, f.read().split())
    result = a + b
    with open(output_path, "w") as f:
        f.write(str(result))
    print(f"Результат записан в {output_path}: {result}")


if __name__ == "__main__":
    sum_two_numbers(3, 7)
    sum_from_file()
