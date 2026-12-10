"""Тесты источников данных и обработки поврежденного CSV."""

import unittest

import context  # noqa: F401  (настройка sys.path)
from sources import CsvSource, MemorySource
from sample_data import CSV_TEXT, MEMORY_DATA


class TestSources(unittest.TestCase):

    def test_memory_source_returns_same_data(self):
        self.assertEqual(MemorySource(MEMORY_DATA).load(), MEMORY_DATA)

    def test_csv_source_matches_memory_source(self):
        self.assertEqual(CsvSource(CSV_TEXT).load(), MEMORY_DATA)

    def test_csv_with_empty_grades_is_parsed(self):
        students = CsvSource(CSV_TEXT).load()
        empty = [s for s in students if not s.has_grades]
        self.assertEqual([s.sid for s in empty], [4])

    def test_bad_header_is_reported(self):
        with self.assertRaises(ValueError):
            CsvSource("ident,name,marks\n1,A,80\n").load()

    def test_broken_row_is_reported(self):
        text = "id,name,grades,debts\n1,Aisha,eighty,0\n"
        with self.assertRaises(ValueError):
            CsvSource(text).load()

    def test_invalid_grade_in_csv_is_not_silently_skipped(self):
        text = "id,name,grades,debts\n1,Aisha,80 101,0\n"
        with self.assertRaises(ValueError):
            CsvSource(text).load()

    def test_empty_csv_body_gives_empty_result(self):
        self.assertEqual(CsvSource("id,name,grades,debts\n").load(), ())


if __name__ == "__main__":
    unittest.main()
