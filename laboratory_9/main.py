import re
import sqlite3

records = [
    {
        "student_name": "Karina",
        "student_group": "CS-24-01",
        "grade": 88,
        "presence": 93,
        "contact": "karina@university.kz",
    },
    {
        "student_name": "Nursultan",
        "student_group": "CS-24-01",
        "grade": 71,
        "presence": 84,
        "contact": "nursultan@university.kz",
    },
    {
        "student_name": "Aruzhan",
        "student_group": "CS-24-02",
        "grade": 95,
        "presence": 98,
        "contact": "aruzhan@university.kz",
    },
    {
        "student_name": "Dias",
        "student_group": "CS-24-02",
        "grade": 67,
        "presence": 61,
        "contact": "dias_university.kz",
    },
    {
        "student_name": "Madina",
        "student_group": "CS-24-03",
        "grade": 85,
        "presence": 76,
        "contact": "madina@university.kz",
    },
    {
        "student_name": "Alikhan",
        "student_group": "CS-24-03",
        "grade": 58,
        "presence": 74,
        "contact": "alikhan@university.kz",
    },
]


def get_successful_students(data):
    return [
        person["student_name"]
        for person in data
        if person["grade"] >= 75
    ]


def get_summary(data):
    excellent_student = any(
        person["grade"] >= 90
        for person in data
    )

    minimum_presence = all(
        person["presence"] >= 60
        for person in data
    )

    mean_grade = (
        sum(person["grade"] for person in data)
        / len(data)
        if data
        else 0
    )

    return {
        "excellent": excellent_student,
        "attendance": minimum_presence,
        "average_grade": round(mean_grade, 1),
    }


def find_errors(data):
    group_mask = r"^[A-Z]{2}-\d{2}-\d{2}$"
    mail_mask = (
        r"^[A-Za-z0-9._%+-]+@"
        r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    )

    wrong_groups = [
        person["student_group"]
        for person in data
        if not re.fullmatch(
            group_mask,
            person["student_group"],
        )
    ]

    wrong_contacts = [
        person["contact"]
        for person in data
        if not re.fullmatch(
            mail_mask,
            person["contact"],
        )
    ]

    return wrong_groups, wrong_contacts


def build_storage(data):
    db = sqlite3.connect(":memory:")
    cur = db.cursor()

    cur.execute(
        """
        CREATE TABLE learners (
            student_name TEXT,
            student_group TEXT,
            grade INTEGER,
            presence INTEGER,
            contact TEXT
        )
        """
    )

    values = [
        (
            person["student_name"],
            person["student_group"],
            person["grade"],
            person["presence"],
            person["contact"],
        )
        for person in data
    ]

    cur.executemany(
        "INSERT INTO learners VALUES (?, ?, ?, ?, ?)",
        values,
    )

    db.commit()

    return db, cur


def create_rating(cur):
    query = """
    SELECT student_name,
           student_group,
           grade
    FROM learners
    WHERE grade >= 70
      AND presence >= 70
    ORDER BY grade DESC
    """

    return cur.execute(query).fetchall()


def get_active_members(data):
    return [
        person["student_name"]
        for person in data
        if person["presence"] >= 85
        and person["grade"] >= 60
    ]


def main():
    print("Успевающие студенты:")
    print(get_successful_students(records))

    print("\nОбщая статистика:")
    print(get_summary(records))

    groups, contacts = find_errors(records)

    print("\nНекорректные группы:")
    print(groups)

    print("Некорректные email:")
    print(contacts)

    db, cur = build_storage(records)

    print("\nРейтинг студентов:")

    for item in create_rating(cur):
        print(item)

    print("\nАктивные студенты:")
    print(get_active_members(records))

    db.close()


if __name__ == "__main__":
    main()
