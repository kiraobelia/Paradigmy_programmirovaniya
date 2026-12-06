"""Тесты для проверки логики обработки оценок и синхронизации мест."""

import unittest

from lab13 import combine, measure, run, summarize
from seats13 import reserve_seats


class TestLab13(unittest.TestCase):
    """Проверяет сценарии из методички для лабораторной работы 13."""

    def test_empty_dataset(self) -> None:
        self.assertEqual(combine([]), (0, 0, 0, 0.0))
        self.assertEqual(run([], summarize), (0, 0, 0, 0.0))

    def test_single_passing_grade(self) -> None:
        self.assertEqual(summarize([60]), (1, 60, 1))
        self.assertEqual(run([[60]], summarize), (1, 60, 1, 60.0))

    def test_sample_grades_0_59_60_100(self) -> None:
        grades = [0, 59, 60, 100]
        self.assertEqual(run([grades], summarize), (4, 219, 2, 54.75))

    def test_unequal_blocks_and_empty_block(self) -> None:
        grades = [10, 60, 80, 50, 90, 40]
        expected = run([grades], summarize)
        blocks = [[], [10, 60], [80], [50, 90, 40], []]
        self.assertEqual(run(blocks, summarize), expected)

    def test_single_vs_multiple_blocks(self) -> None:
        grades = list(range(0, 101, 10))
        single_block = run([grades], summarize)
        multi_blocks = run([grades[:3], grades[3:7], grades[7:]], summarize)
        self.assertEqual(single_block, multi_blocks)

    def test_seats_reservation_invariant(self) -> None:
        accepted, remaining, results = reserve_seats(
            total_seats=5,
            applicants=20,
            max_workers=4,
        )
        self.assertEqual(len(results), 20)
        self.assertEqual(accepted, 5)
        self.assertEqual(remaining, 0)
        self.assertGreaterEqual(remaining, 0)

    def test_repeated_measurements_median(self) -> None:
        blocks = [[50, 70, 80] for _ in range(4)]
        result, med_time = measure(blocks, summarize, pool=None, repeats=3)
        self.assertEqual(result, (12, 800, 8, 200.0 / 3))
        self.assertGreaterEqual(med_time, 0.0)


if _name_ == "_main_":
    unittest.main()
