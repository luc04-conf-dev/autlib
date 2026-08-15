from __future__ import annotations
from typing import Callable, List, Optional

from .errors import RoutineChangedError


class Routine:
    """A rigid routine: once run, it becomes locked against changes unless
    a change is explicitly allowed.

    Usage:
        r = Routine()
        r.add("wake up")
        r.add("coffee")
        r.run()
        r.insert(1, "meeting")  # raises RoutineChangedError
        r.allow_change()
        r.insert(1, "meeting")  # allowed once
    """

    def __init__(self) -> None:
        self._steps: List[str] = []
        self._locked: bool = False
        self._allow_next_change: bool = False

    def add(self, step: str) -> None:
        if self._locked and not self._allow_next_change:
            raise RoutineChangedError(f"A rotina foi alterada.\n\nEtapa inesperada:\n{step}")
        self._steps.append(step)
        self._allow_next_change = False

    def insert(self, index: int, step: str) -> None:
        if self._locked and not self._allow_next_change:
            raise RoutineChangedError(f"A rotina foi alterada.\n\nEtapa inesperada:\n{step}")
        self._steps.insert(index, step)
        self._allow_next_change = False

    def run(self, action: Optional[Callable[[str], None]] = None) -> None:
        """Run the routine steps. Once run, the routine is locked."""
        self._locked = True
        for step in list(self._steps):
            if action is not None:
                try:
                    action(step)
                except Exception:
                    # Routine intentionally does not swallow errors from action,
                    # but it remains locked even if action fails.
                    raise
        return None

    def allow_change(self) -> None:
        """Explicitly permit a single immediate change to the routine."""
        self._allow_next_change = True

    @property
    def steps(self) -> List[str]:
        return list(self._steps)
