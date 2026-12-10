"""Расчетное ядро: ключевое правило в двух эквивалентных реализациях.

Обе функции чистые: не читают файлы, не печатают и не изменяют вход.
Сравнение реализаций проводится внутри одной фиксированной политики.
"""

from model import (
    BELOW_THRESHOLD,
    HAS_DEBTS,
    NO_GRADES,
    Award,
    Decision,
    Rejection,
    validate_threshold,
)

POLICY_STRICT = "strict"  # ни одной академической задолженности
POLICY_SOFT = "soft"      # допускается не более одной задолженности

_DEBT_LIMITS = {POLICY_STRICT: 0, POLICY_SOFT: 1}


def debts_limit(policy: str) -> int:
    """Допустимое число задолженностей для политики."""
    if policy not in _DEBT_LIMITS:
        raise ValueError("Unknown policy")
    return _DEBT_LIMITS[policy]


def imperative(students, threshold: float,
               policy: str = POLICY_STRICT) -> Decision:
    """Императивная реализация: явный цикл и накопление результата."""
    validate_threshold(threshold)
    limit = debts_limit(policy)

    awarded: list[Award] = []
    rejected: list[Rejection] = []

    for student in students:
        if not student.grades:
            rejected.append(Rejection(student.sid, NO_GRADES))
            continue
        if student.debts > limit:
            rejected.append(Rejection(student.sid, HAS_DEBTS))
            continue
        mean = sum(student.grades) / len(student.grades)
        if mean >= threshold:
            awarded.append(Award(student.sid, mean))
        else:
            rejected.append(Rejection(student.sid, BELOW_THRESHOLD))

    awarded.sort(key=lambda award: (-award.mean, award.sid))
    rejected.sort(key=lambda item: item.sid)
    return Decision(tuple(awarded), tuple(rejected))


def _reason(student, threshold: float, limit: int):
    """Причина отказа или None, если стипендия назначается."""
    if not student.grades:
        return NO_GRADES
    if student.debts > limit:
        return HAS_DEBTS
    if sum(student.grades) / len(student.grades) < threshold:
        return BELOW_THRESHOLD
    return None


def functional(students, threshold: float,
               policy: str = POLICY_STRICT) -> Decision:
    """Функциональная реализация: генераторы и композиция преобразований."""
    validate_threshold(threshold)
    limit = debts_limit(policy)

    marked = tuple((student, _reason(student, threshold, limit))
                   for student in students)

    awarded = sorted(
        (Award(student.sid, sum(student.grades) / len(student.grades))
         for student, reason in marked if reason is None),
        key=lambda award: (-award.mean, award.sid),
    )
    rejected = sorted(
        (Rejection(student.sid, reason)
         for student, reason in marked if reason is not None),
        key=lambda item: item.sid,
    )
    return Decision(tuple(awarded), tuple(rejected))


RULES = {"imperative": imperative, "functional": functional}
