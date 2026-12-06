import unittest

from main import (
    records,
    get_successful_students,
    get_summary,
    find_errors,
    get_active_members,
)


class StudentDataTests(unittest.TestCase):

    def test_successful_students(self):
        result = get_successful_students(records)

        self.assertIn("Karina", result)
        self.assertIn("Aruzhan", result)
        self.assertNotIn("Alikhan", result)

    def test_average_grade(self):
        statistics = get_summary(records)

        self.assertIsInstance(
            statistics["average_grade"],
            float,
        )

    def test_excellent_student_exists(self):
        statistics = get_summary(records)

        self.assertTrue(
            statistics["excellent"]
        )

    def test_attendance_requirement(self):
        statistics = get_summary(records)

        self.assertTrue(
            statistics["attendance"]
        )

    def test_invalid_email_found(self):
        _, contacts = find_errors(records)

        self.assertIn(
            "dias_university.kz",
            contacts,
        )

    def test_groups_are_valid(self):
        groups, _ = find_errors(records)

        self.assertEqual(
            groups,
            [],
        )

    def test_active_students(self):
        result = get_active_members(records)

        self.assertIn("Karina", result)
        self.assertIn("Aruzhan", result)
        self.assertNotIn("Alikhan", result)

    def test_students_count(self):
        self.assertEqual(
            len(records),
            6,
        )

    def test_return_type(self):
        result = get_successful_students(records)

        self.assertIsInstance(
            result,
            list,
        )

    def test_contacts_type(self):
        _, contacts = find_errors(records)

        self.assertIsInstance(
            contacts,
            list,
        )


if __name__ == "__main__":
    unittest.main()
