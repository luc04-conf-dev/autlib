"""autlib public API
"""
from .sensory import sound, set_volume_limit, get_volume_limit
from .literal import literal
from .expectations import expect, check, clear_expectations
from .routine import Routine
from .interruptions import focus, interrupt
from .plans import Plan

# Re-export errors for easy catching
from .errors import (
    AutlibError,
    SensoryOverloadError,
    AmbiguityError,
    UnexpectedChangeError,
    RoutineChangedError,
    InterruptionError,
    ScheduleChangeError,
)

__all__ = [
    "sound",
    "set_volume_limit",
    "get_volume_limit",
    "literal",
    "expect",
    "check",
    "clear_expectations",
    "Routine",
    "focus",
    "interrupt",
    "Plan",
    "AutlibError",
    "SensoryOverloadError",
    "AmbiguityError",
    "UnexpectedChangeError",
    "RoutineChangedError",
    "InterruptionError",
    "ScheduleChangeError",
]
