import pytest

from pyrefresh_testing import load_exercise

tc = load_exercise(__file__, "temperature_converter")


@pytest.mark.parametrize("c, f", [(0, 32), (100, 212), (-40, -40), (37, 98.6)])
def test_formulas(c, f):
    assert tc.c_to_f(c) == pytest.approx(f)
    assert tc.f_to_c(f) == pytest.approx(c)


def test_convert_both_ways():
    assert tc.convert(100, "C") == (212.0, "F")
    assert tc.convert(98.6, " f ") == (37.0, "C")


def test_convert_rejects_unknown_unit():
    with pytest.raises(ValueError):
        tc.convert(300, "K")


def test_main(monkeypatch, capsys):
    replies = iter(["100", "c"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    tc.main()
    assert capsys.readouterr().out == "100.0°C is 212.0°F\n"


def test_main_bad_unit(monkeypatch, capsys):
    replies = iter(["1", "x"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    tc.main()
    assert capsys.readouterr().out == "Unknown unit: x\n"
