class Student:
    """Класс студента."""

    def __init__(self, full_name: str, age: int, group_number: str, average_grade: float):
        self.full_name = full_name
        self.age = age
        self.group_number = group_number
        self.average_grade = average_grade

    def get_info(self) -> None:
        """Вывести информацию о студенте."""
        print(f"ФИО: {self.full_name}, Возраст: {self.age}, Группа: {self.group_number}")

    def get_scholarship(self) -> int:
        """Вернуть размер стипендии."""
        if self.average_grade == 5:
            return 6000
        elif self.average_grade >= 4:
            return 4000
        return 0

    def print_scholarship(self) -> None:
        """Вывести размер стипендии."""
        print(f"Стипендия {self.full_name}: {self.get_scholarship()} руб.")

    def compare_scholarship(self, other: "Student") -> str:
        """Сравнить стипендию с другим студентом/аспирантом."""
        my = self.get_scholarship()
        other_ = other.get_scholarship()
        if my > other_:
            return f"{self.full_name} получает стипендию больше, чем {other.full_name}"
        elif my < other_:
            return f"{self.full_name} получает стипендию меньше, чем {other.full_name}"
        return "Стипендии равны"


class Postgraduate(Student):
    """Класс аспиранта."""

    def __init__(self, full_name: str, age: int, group_number: str, average_grade: float, research_topic: str):
        super().__init__(full_name, age, group_number, average_grade)
        self.research_topic = research_topic

    def get_info(self) -> None:
        """Вывести информацию об аспиранте."""
        super().get_info()
        print(f"Научная работа: {self.research_topic}")

    def get_scholarship(self) -> int:
        """Вернуть размер стипендии аспиранта."""
        if self.average_grade == 5:
            return 8000
        elif self.average_grade >= 4:
            return 6000
        return 0


if __name__ == "__main__":
    student = Student("Иванов Иван Иванович", 20, "ИТ-101", 5)
    postgrad = Postgraduate("Петров Пётр Петрович", 25, "ИТ-А01", 4, "Машинное обучение в медицине")

    student.get_info()
    student.print_scholarship()
    print()
    postgrad.get_info()
    postgrad.print_scholarship()
    print()
    print(student.compare_scholarship(postgrad))
