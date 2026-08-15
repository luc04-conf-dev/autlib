import pytest
import autlib
from autlib.errors import SensoryOverloadError


def test_sound_below_limit():
    autlib.set_volume_limit(50)
    autlib.sound(50)  # should not raise


def test_sound_over_limit():
    autlib.set_volume_limit(60)
    with pytest.raises(SensoryOverloadError) as exc:
        autlib.sound(61)
    assert "Volume recebido" in str(exc.value)
    assert "Limite configurado" in str(exc.value)
