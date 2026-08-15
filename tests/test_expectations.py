import pytest
import autlib
from autlib.errors import UnexpectedChangeError


def test_expect_and_check_pass():
    autlib.clear_expectations()
    temperature = 25
    autlib.expect(temperature=25)
    autlib.check()


def test_expect_and_check_fail():
    autlib.clear_expectations()
    temperature = 26
    autlib.expect(temperature=25)
    with pytest.raises(UnexpectedChangeError):
        autlib.check()
