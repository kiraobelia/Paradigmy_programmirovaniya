"""Сервис: связывает источник и расчетное правило.

Источник и правило передаются извне, внутри не создаются.
"""

from model import Decision, ensure_unique_ids
from rules import POLICY_STRICT


class StipendService:
    """Прикладной сервис назначения стипендии."""

    def __init__(self, source, rule, policy: str = POLICY_STRICT) -> None:
        self._source = source
        self._rule = rule
        self._policy = policy

    def execute(self, threshold: float) -> Decision:
        students = self._source.load()
        ensure_unique_ids(students)
        return self._rule(students, threshold, self._policy)
