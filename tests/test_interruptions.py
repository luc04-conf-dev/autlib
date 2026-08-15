import pytest
import autlib
from autlib.errors import InterruptionError


def test_interrupt_within_focus():
    with pytest.raises(InterruptionError):
        with autlib.focus("programming"):
            autlib.interrupt()


def test_no_interrupt_outside():
    # Should not raise when no focus is active
    autlib.interrupt()
