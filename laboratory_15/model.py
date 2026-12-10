                              """Предметная модель подсистемы «Назначение стипендии».

Модуль чистый: не читает файлы, не печатает и не изменяет переданные данные.
"""

from dataclasses import dataclass

MIN_GRADE = 0
MAX_GRADE = 100

# Причины отказа (контракт обоснований)
NO_GRADES = "no_grades"
HAS_DEBTS = "has_debts"
BELOW_THRESHOLD = "below_threshold"


@dataclass(frozen=True)
class Student:
    """Студент. Инварианты проверяются при создании объекта."""

    sid: int
    name: str
    grades: tuple[int, ...]
    debts: int

    def __post_init__(self) -> None:
        if type(self.sid) is not int or self.sid <= 0:
            raise ValueError("Invalid ID")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Invalid name")
        if not isinstance(self.grades, tuple):
            raise ValueError("Tuple required")
        if any(type(g) is not int or not MIN_GRADE <= g <= MAX_GRADE
               for g in self.grades):
            raise ValueError("Invalid grade")
        if type(self.debts) is not int or self.debts < 0:
            raise ValueError("Invalid debts")

    @property
    def has_grades(self) -> bool:
        return len(self.grades) > 0

    def mean(self) -> float:
        """Средний балл. Пустые оценки — ошибка, а не скрытый ноль."""
        if not self.grades:
            raise ValueError("No grades")
        return sum(self.grades) / len(self.grades)


@dataclass(frozen=True)
class Award:
    """Назначенная стипендия."""

    sid: int
    mean: float


@dataclass(frozen=True)
class Rejection:
    """Отказ с обоснованием."""

    sid: int
    reason: str


@dataclass(frozen=True)
class Decision:
    """Результат работы правила: допущенные и отклоненные."""

    awarded: tuple[Award, ...]
    rejected: tuple[Rejection, ...]


def validate_threshold(value: float) -> None:
    """Порог допуска должен быть числом из диапазона оценок."""
    if type(value) not in (int, float) or not MIN_GRADE <= value <= MAX_GRADE:
        raise ValueError("Invalid threshold")


def ensure_unique_ids(students) -> None:
    """Явный отказ при повторяющемся ID, без двойного учета."""
    seen = set()
    for student in students:
        if student.sid in seen:
            raise ValueError(f"Duplicate ID: {student.sid}")
        seen.add(student.sid)
