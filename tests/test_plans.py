import pytest
import autlib
from autlib.errors import ScheduleChangeError


def test_plan_change_raises():
    plan = autlib.Plan()
    plan.schedule("cinema", "20:00")
    with pytest.raises(ScheduleChangeError):
        plan.change("cinema", "19:30")


def test_plan_accept_change():
    plan = autlib.Plan()
    plan.schedule("cinema", "20:00")
    plan.accept_change("cinema")
    plan.change("cinema", "19:30")
    assert plan.get("cinema") == "19:30"
