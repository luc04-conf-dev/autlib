from __future__ import annotations
from dataclasses import dataclass

from .errors import SensoryOverloadError
from typing import Final

_DEFAULT_LIMIT: Final[int] = 87

@dataclass
class _SensoryConfig:
    limit_db: int = _DEFAULT_LIMIT

_config = _SensoryConfig()


def set_volume_limit(limit: int) -> None:
    """Configure the maximum allowed volume (in dB)."""
    if limit < 0:
        raise ValueError("limit must be non-negative")
    _config.limit_db = int(limit)


def get_volume_limit() -> int:
    """Return the currently configured volume limit (dB)."""
    return _config.limit_db


def sound(db: int) -> None:
    """Report a sound at `db` decibels. Raises SensoryOverloadError if over limit.

    Example raised message follows the humorous style required.
    """
    try:
        volume = int(db)
    except Exception:
        raise TypeError("db must be an integer-like value")

    if volume > _config.limit_db:
        msg = (
            "Muito barulho.\n\n"
            f"Volume recebido: {volume} dB\n"
            f"Limite configurado: {_config.limit_db} dB"
        )
        raise SensoryOverloadError(msg)
    # If below or equal limit, be predictably boring and silent.
    return None
