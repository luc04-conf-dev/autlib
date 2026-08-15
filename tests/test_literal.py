import pytest
import autlib
from autlib.errors import AmbiguityError


def test_literal_ambiguous():
    with pytest.raises(AmbiguityError):
        autlib.literal("coloque isso ali")


def test_literal_ok():
    assert autlib.literal("coloque a caneca na mesa") == "coloque a caneca na mesa"
