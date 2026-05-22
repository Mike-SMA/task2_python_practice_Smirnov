import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """Базовый абстрактный класс фигуры."""

    @abstractmethod
    def area(self) -> float:
        """Вычислить площадь."""
        pass

    @abstractmethod
    def perimeter(self) -> float:
        """Вычислить периметр."""
        pass

    def compare_area(self, other: "Shape") -> str:
        """Сравнить площадь с другой фигурой."""
        if self.area() > other.area():
            return f"{self.__class__.__name__} больше по площади"
        elif self.area() < other.area():
            return f"{self.__class__.__name__} меньше по площади"
        return "Площади равны"

    def compare_perimeter(self, other: "Shape") -> str:
        """Сравнить периметр с другой фигурой."""
        if self.perimeter() > other.perimeter():
            return f"{self.__class__.__name__} больше по периметру"
        elif self.perimeter() < other.perimeter():
            return f"{self.__class__.__name__} меньше по периметру"
        return "Периметры равны"


class Square(Shape):
    def __init__(self, side: float):
        self.side = side

    def area(self) -> float:
        return self.side ** 2

    def perimeter(self) -> float:
        return 4 * self.side


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


class Triangle(Shape):
    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c

    def area(self) -> float:
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self) -> float:
        return self.a + self.b + self.c


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


if __name__ == "__main__":
    square = Square(5)
    rectangle = Rectangle(4, 6)
    triangle = Triangle(3, 4, 5)
    circle = Circle(3)

    for shape in [square, rectangle, triangle, circle]:
        print(f"{shape.__class__.__name__}: площадь={shape.area():.2f}, периметр={shape.perimeter():.2f}")

    print()
    print(square.compare_area(rectangle))
    print(circle.compare_perimeter(triangle))
