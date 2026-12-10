"""Одинаковые синтетические наборы для памяти и CSV."""

import context  # noqa: F401  (настройка sys.path)
from model import Student

MEMORY_DATA = (
    Student(1, "Aisha", (85, 85), 0),
    Student(2, "Bekzat", (90, 80), 0),
    Student(3, "Dana", (100, 95), 1),
    Student(4, "Erlan", (), 0),
    Student(5, "Farida", (70, 75), 0),
    Student(6, "Galym", (99, 100, 98), 0),
    Student(7, "Inkar", (84, 85), 0),
    Student(8, "Janna", (100, 70), 0),
    Student(9, "Kairat", (0, 100), 0),
)

CSV_TEXT = (
    "id,name,grades,debts\n"
    "1,Aisha,85 85,0\n"
    "2,Bekzat,90 80,0\n"
    "3,Dana,100 95,1\n"
    "4,Erlan,,0\n"
    "5,Farida,70 75,0\n"
    "6,Galym,99 100 98,0\n"
    "7,Inkar,84 85,0\n"
    "8,Janna,100 70,0\n"
    "9,Kairat,0 100,0\n"
)
