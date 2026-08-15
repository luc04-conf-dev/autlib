from __future__ import annotations
from typing import Dict, Optional

from .errors import ScheduleChangeError


class Plan:
    """A simple plan/schedule manager that treats unexpected changes as errors.

    Example:
        plan = Plan()
        plan.schedule("cinema", "20:00")
        plan.change("cinema", "19:30")  # raises ScheduleChangeError
        plan.accept_change("cinema")
        plan.change("cinema", "19:30")  # allowed
    """

    def __init__(self) -> None:
        self._schedule: Dict[str, str] = {}
        self._accept_next_change: Dict[str, bool] = {}

    def schedule(self, name: str, time: str) -> None:
        self._schedule[name] = time
        self._accept_next_change.pop(name, None)

    def change(self, name: str, new_time: str) -> None:
        if name not in self._schedule:
            # If it wasn't scheduled, consider this an unexpected addition.
            msg = (
                "ScheduleChangeError:\n"
                "O plano foi alterado.\n\n"
                f"Esperado: (nenhum)\n"
                f"Recebido: {new_time}"
            )
            raise ScheduleChangeError(msg)

        expected = self._schedule[name]
        if new_time == expected:
            return None

        # If change was explicitly accepted, apply it and clear the flag.
        if self._accept_next_change.get(name):
            self._schedule[name] = new_time
            self._accept_next_change.pop(name, None)
            return None

        msg = (
            "O plano foi alterado.\n\n"
            f"Esperado: {expected}\n"
            f"Recebido: {new_time}"
        )
        raise ScheduleChangeError(msg)

    def accept_change(self, name: str) -> None:
        """Explicitly accept the next change for `name`."""
        if name not in self._schedule:
            raise KeyError(f"No plan item named {name!r} to accept change for")
        self._accept_next_change[name] = True

    def get(self, name: str) -> Optional[str]:
        return self._schedule.get(name)

    @property
    def items(self):
        return dict(self._schedule)
