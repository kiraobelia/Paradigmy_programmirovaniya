import asyncio
import time
from typing import Any

STOP_MARKER = object()

STUDENT_DATA: list[dict[str, Any]] = [
    {"name": "Karina", "score": 89},
    {"name": "Aruzhan", "score": 58},
    {"name": "Dias", "score": 76},
    {"name": "", "score": 93},
    {"name": "Alikhan", "score": 110},
]


async def data_source(
    storage: asyncio.Queue[Any],
    dataset: list[dict[str, Any]],
    workers: int,
) -> None:
    for item in dataset:
        await asyncio.sleep(0.15)
        await storage.put(item)
        print("Добавлена запись:", item)

    for _ in range(workers):
        await storage.put(STOP_MARKER)


def check_student(data: dict[str, Any]) -> None:
    if not isinstance(data, dict):
        raise ValueError("Ожидается словарь")

    name = str(data.get("name", "")).strip()
    score = data.get("score")

    if not name:
        raise ValueError("Имя студента отсутствует")

    if (
        isinstance(score, bool)
        or not isinstance(score, (int, float))
        or score < 0
        or score > 100
    ):
        raise ValueError(
            "Балл должен находиться в диапазоне 0..100"
        )


async def analyze_student(
    data: dict[str, Any],
    limit: float = 1.0,
) -> dict[str, Any]:

    async with asyncio.timeout(limit):
        await asyncio.sleep(0.25)

        check_student(data)

        mark = float(data["score"])

        return {
            "name": data["name"],
            "score": mark,
            "result": (
                "успешно"
                if mark >= 60
                else "неуспешно"
            ),
        }


async def worker_task(
    worker_name: str,
    storage: asyncio.Queue[Any],
    processed: list[dict[str, Any]],
    problems: list[str],
    limit: float = 1.0,
) -> None:

    while True:
        value = await storage.get()

        try:
            if value is STOP_MARKER:
                print(f"{worker_name} остановлен")
                return

            try:
                report = await analyze_student(
                    value,
                    limit=limit,
                )

                processed.append(report)

                print(
                    f"{worker_name} завершил обработку:"
                    f" {report}"
                )
