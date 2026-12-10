"""Тесты инвариантов предметной модели."""

import unittest

import context  # noqa: F401  (настройка sys.path)
from model import Student, ensure_unique_ids, validate_threshold


class TestStudentInvariants(unittest.TestCase):

    def test_valid_student_is_created(self):
        student = Student(1, "Aisha", (80, 90), 0)
        self.assertEqual(student.sid, 1)
        self.assertEqual(student.mean(), 85.0)

    def test_invalid_id_is_rejected(self):
        with self.assertRaises(ValueError):
            Student(0, "Aisha", (80,), 0)

    def test_invalid_grade_is_rejected(self):
        with self.assertRaises(ValueError):
            Student(1, "Aisha", (80, 101), 0)

    def test_grades_must_be_tuple(self):
        with self.assertRaises(ValueError):
            Student(1, "Aisha", [80, 90], 0)

    def test_negative_debts_are_rejected(self):
        with self.assertRaises(ValueError):
            Student(1, "Aisha", (80,), -1)

    def test_student_is_immutable(self):
        student = Student(1, "Aisha", (80,), 0)
        with self.assertRaises(Exception):
            student.sid = 2

    def test_mean_of_empty_grades_raises(self):
        student = Student(4, "Erlan", (), 0)
        self.assertFalse(student.has_grades)
        with self.assertRaises(ValueError):
            student.mean()


class TestValidators(unittest.TestCase):

    def test_threshold_out_of_range_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_threshold(101)

    def test_threshold_of_wrong_type_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_threshold("85")

    def test_duplicate_id_is_rejected(self):
        data = (Student(1, "A", (80,), 0), Student(1, "B", (90,), 0))
        with self.assertRaises(ValueError):
            ensure_unique_ids(data)


if __name__ == "__main__":
    unittest.main()
