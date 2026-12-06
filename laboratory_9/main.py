import re
import sqlite3

students = [
    {
        "name": "Aida",
        "group": "IS-24-01",
        "score": 82,
        "attendance": 91,
        "email": "aida@atu.edu.kz",
    },
    {
        "name": "Miras",
        "group": "IS-24-01",
        "score": 69,
        "attendance": 88,
        "email": "miras@atu.edu.kz",
    },
    {
        "name": "Dana",
        "group": "IS-24-02",
        "score": 91,
        "attendance": 96,
        "email": "dana@atu.edu.kz",
    },
    {
        "name": "Timur",
        "group": "IS-24-02",
        "score": 74,
        "attendance": 62,
        "email": "timur_at_atu.kz",
    },
    {
        "name": "Aliya",
        "group": "IS-24-03",
        "score": 87,
        "attendance": 79,
        "email": "aliya@atu.edu.kz",
    },
    {
        "name": "Arman",
        "group": "IS-24-03",
        "score": 55,
        "attendance": 72,
        "email": "arman@atu.edu.kz",
    },
]


def students_with_good_score(
