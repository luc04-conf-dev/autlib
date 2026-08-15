from __future__ import annotations
from contextlib import contextmanager
from typing import List

from .errors import InterruptionError

_active_contexts: List[str] = []


def interrupt() -> None:
    """Signal an interruption. If there is an active focus context,
    raise InterruptionError immediately.
    """
    if _active_contexts:
        # Humorous message as requested
        msg = "Contexto mental perdido.\n\nRecalculando contexto..."
        raise InterruptionError(msg)
    # If no active context, do nothing (no listener to disturb).
    return None


@contextmanager
def focus(name: str):
    """Context manager representing a focused mental context.

    If interrupt() is called while focus is active, interrupt() will raise.
    """
    _active_contexts.append(name)
    try:
        yield
    finally:
        try:
            _active_contexts.pop()
        except Exception:
            pass
