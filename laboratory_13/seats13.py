"""Лабораторная работа 13: синхронизация доступа к общему ресурсу с Lock."""

from concurrent.futures import ThreadPoolExecutor
from threading import Lock


def reserve_seats(
    total_seats: int = 5,
    applicants: int = 20,
    max_workers: int = 4,
) -> tuple[int, int, list[tuple[int, bool]]]:
    """Регистрирует заявки на ограниченное число мест под защитой Lock."""
    remaining = total_seats
    lock = Lock()

    def register(student: int) -> tuple[int, bool]:
        nonlocal remaining
        with lock:
            if remaining == 0:
                return student, False
            remaining -= 1
            return student, True

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(register, range(applicants)))

    accepted = sum(1 for _, success in results if success)
    return accepted, remaining, results


def main() -> None:
    """Запускает проверку инварианта регистрации мест."""
    accepted, remaining, _ = reserve_seats(total_seats=5, applicants=20, max_workers=4)
    assert accepted == 5 and remaining == 0
    print("Зарегистрировано:", accepted)
    print("Осталось мест:", remaining)


if _name_ == "_main_":
    main()
