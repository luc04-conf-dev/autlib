import pytest
import autlib
from autlib.errors import RoutineChangedError


def test_routine_locking():
    routine = autlib.Routine()
    routine.add("acordar")
    routine.add("café")
    routine.add("programar")
    routine.run()
    with pytest.raises(RoutineChangedError):
        routine.insert(1, "reunião")


def test_allow_change():
    routine = autlib.Routine()
    routine.add("a")
    routine.add("b")
    routine.run()
    routine.allow_change()
    routine.insert(1, "x")  # allowed once
    assert "x" in routine.steps
