import unittest

from main import (
    validate_score,
    validate_scores,
    normalize_scores,
    average,
    student_rating,
    recursive_max,
    recursive_position,
    sort_rating,
)


class StudentFunctionsTest(unittest.TestCase):
    """Тестирование функций обработки успеваемости."""

    def test_valid_score(self):
        self.assertEqual(validate_score(85), 85.0)

    def test_string_score_error(self):
        with self.assertRaises(TypeError):
            validate_score("85")

    def test_boolean_score_error(self):
        with self.assertRaises(TypeError):
            validate_score(False)

    def test_score_outside_range(self):
        with self.assertRaises(ValueError):
            validate_score(150)

    def test_source_list_remains_unchanged(self):
        marks = [55, 75, 95]
        before = marks.copy()

        validate_scores(marks)

        self.assertEqual(marks, before)

    def test_normalization_result(self):
        expected = [0.4, 0.8, 1.0]
        actual = normalize_scores([40, 80, 100])

        self.assertEqual(actual, expected)

    def test_average_calculation(self):
        self.assertEqual(average([50, 70, 90]), 70.0)

    def test_average_for_empty_list(self):
        self.assertIsNone(average([]))

    def test_student_has_access(self):
        info = student_rating([70, 75, 80])

        self.assertEqual(info["status"], "допущен")

    def test_maximum_recursive(self):
        values = [15, 95, 45, 70]

        self.assertEqual(recursive_max(values), 95)

    def test_maximum_empty_sequence(self):
        with self.assertRaises(ValueError):
            recursive_max([])

    def test_position_found(self):
        data = [5, 10, 15, 20]

        self.assertEqual(
            recursive_position(data, 15),
            2,
        )

    def test_position_missing(self):
        data = [5, 10, 15, 20]

        self.assertEqual(
            recursive_position(data, 100),
            -1,
        )

    def test_students_ranking_order(self):
        group = {
            "Dana": [60, 70],
            "Amina": [95, 100],
        }

        ranking = sort_rating(group)

        self.assertEqual(ranking[0][0], "Amina")
        self.assertEqual(ranking[1][0], "Dana")

    def test_student_rating_does_not_modify_data(self):
        marks = [60, 80, 100]
        copy_marks = marks.copy()

        student_rating(marks)

        self.assertEqual(marks, copy_marks)


if __name__ == "__main__":
    unittest.main()
