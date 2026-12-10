"""Интеграционные тесты: сервис, два источника и два правила."""

import unittest

import context  # noqa: F401  (настройка sys.path)
from model import Student
from rules import functional, imperative
from sample_data import CSV_TEXT, MEMORY_DATA
from service import StipendService
from sources import CsvSource, MemorySource

EXPECTED = [(6, 99.0), (1, 85.0), (2, 85.0), (8, 85.0)]


class TestServiceIntegration(unittest.TestCase):

    def test_all_four_combinations_give_same_result(self):
        sources = (MemorySource(MEMORY_DATA), CsvSource(CSV_TEXT))
        for source in sources:
            for rule in (imperative, functional):
                with self.subTest(source=type(source).__name__,
                                  rule=rule.__name__):
                    decision = StipendService(source, rule).execute(85)
                    self.assertEqual(
                        [(a.sid, a.mean) for a in decision.awarded], EXPECTED)

    def test_source_can_be_replaced_without_changing_rule(self):
        memory = StipendService(MemorySource(MEMORY_DATA), imperative)
        csv_based = StipendService(CsvSource(CSV_TEXT), imperative)
        self.assertEqual(memory.execute(85), csv_based.execute(85))

    def test_duplicate_id_is_rejected_by_service(self):
        data = (Student(1, "A", (90,), 0), Student(1, "B", (80,), 0))
        service = StipendService(MemorySource(data), imperative)
        with self.assertRaises(ValueError):
            service.execute(85)

    def test_corrupted_csv_is_not_silently_ignored(self):
        service = StipendService(CsvSource("id,name\n1,A\n"), functional)
        with self.assertRaises(ValueError):
            service.execute(85)

    def test_rejections_are_reported_with_reasons(self):
        decision = StipendService(MemorySource(MEMORY_DATA),
                                  functional).execute(85)
        self.assertEqual([r.sid for r in decision.rejected], [3, 4, 5, 7, 9])


if __name__ == "__main__":
    unittest.main()
