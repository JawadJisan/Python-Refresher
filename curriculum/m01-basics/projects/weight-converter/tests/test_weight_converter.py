import pytest

from pyrefresh_testing import load_exercise

wc = load_exercise(__file__, "weight_converter")


def run_main(monkeypatch, capsys, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    wc.main()
    return capsys.readouterr().out


def test_lb_to_kg():
    assert wc.convert_weight(150, "lb") == (68.04, "kg")


def test_kg_to_lb():
    assert wc.convert_weight(70, "kg") == (154.32, "lb")


@pytest.mark.parametrize("unit", [" KG ", "k", "K"])
def test_unit_is_flexible(unit):
    assert wc.convert_weight(70, unit) == (154.32, "lb")


def test_bad_unit_raises():
    with pytest.raises(ValueError):
        wc.convert_weight(70, "stone")


def test_main_prints_two_decimals(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, "150", "lb")
    assert out == "Your weight is 68.04 kg.\n"


def test_main_handles_bad_unit(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, "70", "oz")
    assert out == "Unknown unit: oz\n"
