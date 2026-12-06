import asyncio

from lab12 import start_processing


async def test_correct_records() -> None:
    dataset = [
        {"name": "Karina", "score": 95},
        {"name": "Aruzhan", "score": 74},
        {"name": "Dias", "score": 61},
    ]

    result = await start_processing(
        dataset,
        queue_size=3,
        workers=2,
    )

    assert result["processed"] == 3
    assert result["failed"] == 0


async def test_blank_name() -> None:
    dataset = [
        {"name": " ", "score": 80},
        {"name": "Karina", "score": 70},
    ]

    result = await start_processing(
        dataset,
        queue_size=2,
        workers=2,
    )

    assert result["processed"] == 1
    assert result["failed"] == 1


async def test_invalid_scores() -> None:
    dataset = [
        {"name": "Karina", "score": -10},
        {"name": "Dias", "score": 150},
        {"name": "Aruzhan", "score": 90},
    ]

    result = await start_processing(
        dataset,
        queue_size=2,
        workers=2,
    )

    
