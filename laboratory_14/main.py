"""Лабораторная работа № 14. Мультипарадигменные языки.

Подсистема формирования рейтинга студентов:
- объектная модель с инвариантами (Student);
- чистые функции расчета и сменные политики отбора;
- разбор CSV-данных и процедурная оболочка main с выводом в консоль.
"""

from _future_ import annotations

import csv
from dataclasses import dataclass
import io
from typing import Callable

GradePolicy = Callable[["Student", float, float], bool]


@dataclass(frozen=True)
class Student:
    """Неизменяемая модель студента с проверкой инвариантов."""

    student_id: int
    name: str
    grades: tuple[int, ...]

    def _post_init_(self) -> None:
        if type(self.student_id) is not int or self.student_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Имя не должно быть пустым")
        if not isinstance(self.grades, tuple):
            raise ValueError("Оценки должны храниться в кортеже tuple")
        if any(type(g) is not int or not (0 <= g <= 100) for g in self.grades):
            raise ValueError("Каждая оценка должна быть целым числом от 0 до 100")


def mean_grade(student: Student) -> float | None:
    """Чистая функция вычисления среднего балла без округления.

    Возвращает None, если у студента нет оценок.
    """
    if not student.grades:
        return None
    return sum(student.grades) / len(student.grades)


def policy_threshold_only(student: Student, average: float, threshold: float) -> bool:
    """Политика 1: отбор строго по порогу среднего балла."""
    _ = student
    return average >= threshold


def policy_no_grade_below_60(
    student: Student, average: float, threshold: float
) -> bool:
    """Политика 2 (расширение): допуск при среднем >= порога либо при отсутствии
    оценок ниже 60 (если средний балл не ниже 60).
    """
    if average >= threshold:
        return True
    return average >= 60.0 and all(grade >= 60 for grade in student.grades)


def build_rating(
    students: tuple[Student, ...] | list[Student],
    threshold: int | float,
    policy: GradePolicy = policy_threshold_only,
) -> list[tuple[int, str, float]]:
    """Чистая функция формирования рейтинга.

    Не изменяет входную коллекцию и не округляет средний балл до проверки порога.
    Сортировка: по убыванию среднего балла, при равенстве — по возрастанию ID.
    """
    if (
        type(threshold) not in (int, float)
        or isinstance(threshold, bool)
        or not (0 <= threshold <= 100)
    ):
        raise ValueError("Порог должен быть числом в диапазоне от 0 до 100")

    rows: list[tuple[int, str, float]] = []
    seen_ids: set[int] = set()

    for student in students:
        if student.student_id in seen_ids:
            raise ValueError(f"Повторяющийся ID студента: {student.student_id}")
        seen_ids.add(student.student_id)

        average = mean_grade(student)
        if average is not None and policy(student, average, float(threshold)):
            rows.append((student.student_id, student.name, average))

    return sorted(rows, key=lambda row: (-row[2], row[0]))


def parse_students(text: str) -> tuple[Student, ...]:
    """Преобразует CSV-текст (student_id,name,grades) в кортеж объектов Student."""
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames != ["student_id", "name", "grades"]:
        raise ValueError("Неверный заголовок CSV; ожидается: student_id,name,grades")

    parsed: list[Student] = []
    for line_number, row in enumerate(reader, start=2):
        try:
            if None in row or any(value is None for value in row.values()):
                raise ValueError("Неверное число полей в строке")

            raw_id = row["student_id"].strip()
            if not raw_id.lstrip("-").isdigit():
                raise ValueError("Некорректный формат student_id")
            student_id = int(raw_id)

            name = row["name"].strip()
            raw_grades = row["grades"].strip()
            if not raw_grades:
                grades: tuple[int, ...] = ()
            else:
                grade_items: list[int] = []
                for item in raw_grades.split(";"):
                    token = item.strip()
                    if not token or not token.lstrip("-").isdigit():
                        raise ValueError(f"Некорректная оценка: '{item}'")
                    grade_items.append(int(token))
                grades = tuple(grade_items)

            parsed.append(Student(student_id=student_id, name=name, grades=grades))
        except ValueError as error:
            raise ValueError(f"Строка {line_number}: {error}") from error

    return tuple(parsed)


def main() -> None:
    """Процедурная оболочка: разбирает вход, вычисляет рейтинг и выводит результат."""
    csv_text = (
        "student_id,name,grades\n"
        "102,Алия,80;90\n"
        "101,Дамир,85\n"
        "103,Мадина,\n"
    )

    try:
        students = parse_students(csv_text)
        rating = build_rating(students, threshold=85, policy=policy_threshold_only)
    except ValueError as error:
        print("Ошибка данных:", error)
        return

    for student_id, name, average in rating:
        print(f"{student_id} {name}: {average:.2f}")


if _name_ == "_main_":
    main()
