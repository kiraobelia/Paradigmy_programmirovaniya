"""Лабораторная работа 13: параллельное и конкурентное программирование."""

from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from random import Random
from statistics import median
from time import perf_counter, sleep


def summarize(block: list[int]) -> tuple[int, int, int]:
    """Подсчитывает количество оценок, сумму и число оценок >= 60 в блоке."""
    count = 0
    total = 0
    passed = 0
    for grade in block:
        count += 1
        total += grade
        if grade >= 60:
            passed += 1
    return count, total, passed


def load_and_summarize(block: list[int]) -> tuple[int, int, int]:
    """Имитирует ожидание ввода-вывода и считает статистику по блоку."""
    sleep(0.1)
    return summarize(block)


def combine(parts: list[tuple[int, int, int]]) -> tuple[int, int, int, float]:
    """Объединяет частичную статистику и вычисляет общий средний балл."""
    count = sum(part[0] for part in parts)
    total = sum(part[1] for part in parts)
    passed = sum(part[2] for part in parts)
    average = total / count if count else 0.0
    return count, total, passed, average


def run(
    blocks: list[list[int]],
    function,
    pool=None,
    max_workers: int = 2,
) -> tuple[int, int, int, float]:
    """Запускает обработку блоков последовательно или в пуле потоков/процессов."""
    if pool is None:
        parts = list(map(function, blocks))
    else:
        with pool(max_workers=max_workers) as executor:
            parts = list(executor.map(function, blocks))
    return combine(parts)


def measure(
    blocks: list[list[int]],
    function,
    pool=None,
    repeats: int = 3,
    max_workers: int = 2,
) -> tuple[tuple[int, int, int, float], float]:
    """Выполняет несколько замеров времени и возвращает результат и медиану."""
    durations = []
    result = None
    for _ in range(repeats):
        started = perf_counter()
        result = run(blocks, function, pool, max_workers=max_workers)
        durations.append(perf_counter() - started)
    return result, median(durations)


def main() -> None:
    """Генерирует данные, проверяет модели и выводит медиану времени."""
    rng = Random(13)
    grades = [rng.randrange(101) for _ in range(200_000)]
    block_size = 25_000
    blocks = [grades[i : i + block_size] for i in range(0, len(grades), block_size)]

    cases = [
        ("CPU последовательно", summarize, None),
        ("CPU процессы", summarize, ProcessPoolExecutor),
        ("I/O последовательно", load_and_summarize, None),
        ("I/O потоки", load_and_summarize, ThreadPoolExecutor),
    ]

    expected = run(blocks, summarize)
    for title, function, pool in cases:
        result, seconds = measure(blocks, function, pool)
        assert result == expected
        print(title, result, f"{seconds:.4f} с")


if _name_ == "_main_":
    main()
