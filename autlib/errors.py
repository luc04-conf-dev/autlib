from __future__ import annotations

class AutlibError(Exception):
    """Base class for autlib exceptions."""


class SensoryOverloadError(AutlibError):
    """Raised when a sensory threshold is exceeded (e.g., volume)."""


class AmbiguityError(AutlibError):
    """Raised when vague or ambiguous language is used."""


class UnexpectedChangeError(AutlibError):
    """Raised when an observed value differs from an expected value."""


class RoutineChangedError(AutlibError):
    """Raised when a Routine is modified after being locked."""


class InterruptionError(AutlibError):
    """Raised when an interruption occurs inside a focus context."""


class ScheduleChangeError(AutlibError):
    """Raised when a Plan's scheduled item changes unexpectedly."""
