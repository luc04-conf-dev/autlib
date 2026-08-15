from __future__ import annotations
import inspect
from typing import Any, Dict, Optional

from .errors import UnexpectedChangeError

_expected: Dict[str, Any] = {}


def expect(**kwargs: Any) -> None:
    """Register expected variable values.

    Example: expect(temperature=25)
    """
    for k, v in kwargs.items():
        _expected[k] = v


def clear_expectations() -> None:
    _expected.clear()


def check(caller_locals: Optional[Dict[str, Any]] = None) -> None:
    """Compare stored expectations against current values.

    If caller_locals is None, attempt to inspect the caller's local variables.
    """
    if caller_locals is None:
        frame = inspect.currentframe()
        if frame is None or frame.f_back is None:
            raise RuntimeError("Unable to inspect caller frame for check()")
        caller_locals = frame.f_back.f_locals

    for name, expected in _expected.items():
        if name not in caller_locals:
            msg = (
                "Mudança inesperada detectada.\n\n"
                "Esperado:\n"
                f"{name} = {expected!r}\n\n"
                "Recebido:\n"
                f"{name} ausente"
            )
            raise UnexpectedChangeError(msg)

        received = caller_locals[name]
        if received != expected:
            msg = (
                "Mudança inesperada detectada.\n\n"
                "Esperado:\n"
                f"{name} = {expected!r}\n\n"
                "Recebido:\n"
                f"{name} = {received!r}"
            )
            raise UnexpectedChangeError(msg)

    return None
