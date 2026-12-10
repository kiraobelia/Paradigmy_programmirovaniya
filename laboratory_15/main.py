"""CLI: единственное место ввода и вывода."""

import argparse
import sys

from model import Student
from rules import POLICY_SOFT, POLICY_STRICT, RULES
from service import StipendService
from sources import CsvSource, MemorySource, read_text

DEMO_STUDENTS = (
    Student(1, "Aisha", (85, 85), 0),
    Student(2, "Bekzat", (90, 80), 0),
    Student(3, "Dana", (100, 95), 1),
    Student(4, "Erlan", (), 0),
    Student(5, "Farida", (70, 75), 0),
    Student(6, "Galym", (99, 100, 98), 0),
    Student(7, "Inkar", (84, 85), 0),
    Student(8, "Janna", (100, 70), 0),
    Student(9, "Kairat", (0, 100), 0),
)

REASON_TEXT = {
    "no_grades": "нет оценок",
    "has_debts": "академическая задолженность",
    "below_threshold": "средний балл ниже порога",
}


def build_source(args):
    if args.source == "memory":
        return MemorySource(DEMO_STUDENTS)
    return CsvSource(read_text(args.file))


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Лабораторная работа 15. Вариант 1: назначение стипендии")
    parser.add_argument("--source", choices=("memory", "csv"), default="memory")
    parser.add_argument("--file", default="data/students.csv")
    parser.add_argument("--rule", choices=tuple(RULES), default="imperative")
    parser.add_argument("--policy", choices=(POLICY_STRICT, POLICY_SOFT),
                        default=POLICY_STRICT)
    parser.add_argument("--threshold", type=float, default=85.0)
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    try:
        service = StipendService(build_source(args), RULES[args.rule],
                                 args.policy)
        decision = service.execute(args.threshold)
    except FileNotFoundError:
        print(f"Файл не найден: {args.file}", file=sys.stderr)
        return 2
    except ValueError as error:
        print(f"Ошибка данных: {error}", file=sys.stderr)
        return 1

    print(f"Источник: {args.source}; правило: {args.rule}; "
          f"политика: {args.policy}; порог: {args.threshold}")
    print(f"\nСтипендия назначена ({len(decision.awarded)}):")
    for award in decision.awarded:
        print(f"  ID {award.sid}: средний балл {award.mean:.2f}")
    print(f"\nОтказано ({len(decision.rejected)}):")
    for item in decision.rejected:
        print(f"  ID {item.sid}: {REASON_TEXT.get(item.reason, item.reason)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
