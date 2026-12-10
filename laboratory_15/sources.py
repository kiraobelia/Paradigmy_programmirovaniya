"""Источники данных: память и CSV. Расчетное ядро не знает формат CSV."""

import csv
from io import StringIO

from model import Student


class MemorySource:
    """Источник данных в памяти."""

    def __init__(self, students) -> None:
        self._students = tuple(students)

    def load(self) -> tuple[Student, ...]:
        return self._students


class CsvSource:
    """Адаптер CSV. Получает текст, а не путь: не зависит от файловой системы."""

    REQUIRED = ("id", "name", "grades", "debts")

    def __init__(self, text: str) -> None:
        self._text = text

    def load(self) -> tuple[Student, ...]:
        reader = csv.DictReader(StringIO(self._text))
        header = tuple(f.strip() for f in (reader.fieldnames or ()))
        if header != self.REQUIRED:
            raise ValueError(f"Bad CSV header: {header}")

        students = []
        for line, row in enumerate(reader, start=2):
            try:
                students.append(Student(
                    sid=int(row["id"]),
                    name=(row["name"] or "").strip(),
                    grades=tuple(int(g) for g in (row["grades"] or "").split()),
                    debts=int(row["debts"]),
                ))
            except (TypeError, ValueError, AttributeError) as error:
                raise ValueError(f"Bad CSV row {line}: {error}") from error
        return tuple(students)


def read_text(path: str) -> str:
    """Граница ввода-вывода: чтение файла UTF-8 вынесено из адаптера."""
    with open(path, encoding="utf-8") as handle:
        return handle.read()
