"""Модульные тесты для лабораторной работы № 14."""

from typing import Callable

from lab14 import (
    Student,
    build_rating,
    mean_grade,
    parse_students,
    policy_no_grade_below_60,
    policy_threshold_only,
)


def expect_error(action: Callable[[], object]) -> None:
    """Проверяет, что вызываемый код выбрасывает ValueError."""
    try:
        action()
    except ValueError:
        return
    raise AssertionError("Ожидалось исключение ValueError")


def test_all() -> None:
    """Набор проверок контрактов, границ, чистоты и сменных политик."""
    a = Student(102, "Алия", (80, 90))
    b = Student(101, "Дамир", (85,))
    c = Student(103, "Мадина", ())
    data = (a, b, c)

    expected = [(101, "Дамир", 85.0), (102, "Алия", 85.0)]
    assert build_rating(data, 85) == expected
    assert build_rating(data, 85) == build_rating(data, 85)
    assert data == (a, b, c)

    assert mean_grade(c) is None
    assert build_rating((), 80) == []
    assert build_rating((Student(1, "Тест", (0, 100)),), 50) == [(1, "Тест", 50.0)]
    assert build_rating((Student(2, "Порог", (70, 80)),), 75) == [(2, "Порог", 75.0)]
    assert build_rating((Student(3, "Ниже", (74, 75)),), 75) == []

    s_pass_no_low = Student(201, "Тимур", (70, 75))
    s_has_low = Student(202, "Аружан", (55, 95))
    sample = (s_pass_no_low, s_has_low)
    assert build_rating(sample, 80, policy=policy_threshold_only) == []
    assert build_rating(sample, 80, policy=policy_no_grade_below_60) == [
        (201, "Тимур", 72.5)
    ]

    expect_error(lambda: Student(1, "A", (101,)))
    expect_error(lambda: Student(1, "A", (-1,)))
    expect_error(lambda: Student(0, "A", (80,)))
    expect_error(lambda: Student(1, "   ", (80,)))
    expect_error(lambda: build_rating((a, a), 80))
    expect_error(lambda: build_rating(data, -1))
    expect_error(lambda: build_rating(data, True))  # type: ignore[arg-type]
    expect_error(lambda: parse_students("id,name,grades\n1,Алия,90\n"))
    expect_error(lambda: parse_students("student_id,name,grades\n1,Алия\n"))
    expect_error(lambda: parse_students("student_id,name,grades\n1,Алия,abc\n"))


if _name_ == "_main_":
    test_all()
    print("Все тесты пройдены успешно.")
