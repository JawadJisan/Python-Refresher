import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_temperature")


def test_conversions():
    t = ex.Temperature(100)
    assert t.fahrenheit == 212.0
    assert t.kelvin == pytest.approx(373.15)


def test_fahrenheit_setter():
    t = ex.Temperature(100)
    t.fahrenheit = 32
    assert t.celsius == pytest.approx(0.0)


def test_validation():
    with pytest.raises(ValueError):
        ex.Temperature(-300)
    t = ex.Temperature(0)
    with pytest.raises(ValueError):
        t.celsius = -274


def test_kelvin_read_only():
    with pytest.raises(AttributeError):
        ex.Temperature(0).kelvin = 5
