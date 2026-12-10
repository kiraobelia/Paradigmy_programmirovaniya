"""Тесты ключевого правила и эквивалентности двух реализаций."""

import unittest

import context  # noqa: F401  (настройка sys.path)
from model import BELOW_THRESHOLD, HAS_DEBTS, NO_GRADES, Student
from rules import POLICY_SOFT, POLICY_STRICT, functional, imperative

DATA = (
    Student(1, "Aisha", (85, 85), 0),     # 85.0 — граница, допуск
    Student(2, "Bekzat", (90, 80), 0),    # 85.0 — равенство показателя
    Student(3, "Dana", (100, 95), 1),     # задолженность
    Student(4, "Erlan", (), 0),           # нет оценок
    Student(5, "Farida", (70, 75), 0),    # 72.5 — ниже порога
    Student(6, "Galym", (99, 100, 98), 0),  # 99.0 — лидер
    Student(7, "Inkar", (84, 85), 0),     # 84.5 — ниже порога
    Student(8, "Janna", (100, 70), 0),    # 85.0 — равенство показателя
    Student(9, "Kairat", (0, 100), 0),    # 50.0 — ниже порога
)

IMPLEMENTATIONS = (imperative, functional)


class TestRuleBehaviour(unittest.TestCase):

    def test_normal_case_matches_manual_calculation(self):
        for rule in IMPLEMENTATIONS:
            with self.subTest(rule=rule.__name__):
                awarded = rule(DATA, 85).awarded
                self.assertEqual([(a.sid, a.mean) for a in awarded],
                                 [(6, 99.0), (1, 85.0), (2, 85.0), (8, 85.0)])

    def test_empty_collection_gives_empty_result(self):
        for rule in IMPLEMENTATIONS:
            with self.subTest(rule=rule.__name__):
                decision = rule((), 85)
                self.assertEqual(decision.awarded, ())
                self.assertEqual(decision.rejected, ())

    def test_boundary_value_is_included(self):
        boundary = (Student(1, "Aisha", (85, 85), 0),)
        for rule in IMPLEMENTATIONS:
            with self.subTest(rule=rule.__name__):
                self.assertEqual(len(rule(boundary, 85).awarded), 1)
                self.assertEqual(len(rule(boundary, 85.01).awarded), 0)

    def test_equal_means_are_ordered_by_id(self):
        for rule in IMPLEMENTATIONS:
            with self.subTest(rule=rule.__name__):
                ties = [a.sid for a in rule(DATA, 85).awarded if a.mean == 85.0]
                self.assertEqual(ties, sorted(ties))

    def test_empty_grades_give_explicit_reason(self):
        for rule in IMPLEMENTATIONS:
            with self.subTest(rule=rule.__name__):
                reasons = dict((r.sid, r.reason) for r in rule(DATA, 85).rejected)
                self.assertEqual(reasons[4], NO_GRADES)
                self.assertEqual(reasons[3], HAS_DEBTS)
                self.assertEqual(reasons[5], BELOW_THRESHOLD)

    def test_soft_policy_allows_one_debt(self):
        for rule in IMPLEMENTATIONS:
            with self.subTest(rule=rule.__name__):
                strict = [a.sid for a in rule(DATA, 85, POLICY_STRICT).awarded]
                soft = [a.sid for a in rule(DATA, 85, POLICY_SOFT).awarded]
                self.assertNotIn(3, strict)
                self.assertIn(3, soft)

    def test_invalid_threshold_raises(self):
        for rule in IMPLEMENTATIONS:
            with self.subTest(rule=rule.__name__):
                with self.assertRaises(ValueError):
                    rule(DATA, -1)

    def test_unknown_policy_raises(self):
        for rule in IMPLEMENTATIONS:
            with self.subTest(rule=rule.__name__):
                with self.assertRaises(ValueError):
                    rule(DATA, 85, "unknown")

    def test_input_is_not_modified(self):
        before = tuple(DATA)
        imperative(DATA, 85)
        functional(DATA, 85)
        self.assertEqual(before, tuple(DATA))


class TestEquivalence(unittest.TestCase):

    def test_two_implementations_agree_on_all_thresholds(self):
        for policy in (POLICY_STRICT, POLICY_SOFT):
            for threshold in (0, 50, 84.5, 85, 85.5, 99, 100):
                with self.subTest(policy=policy, threshold=threshold):
                    self.assertEqual(imperative(DATA, threshold, policy),
                                     functional(DATA, threshold, policy))

    def test_two_implementations_agree_on_subsets(self):
        for size in range(len(DATA) + 1):
            subset = DATA[:size]
            with self.subTest(size=size):
                self.assertEqual(imperative(subset, 85),
                                 functional(subset, 85))


if __name__ == "__main__":
    unittest.main()
