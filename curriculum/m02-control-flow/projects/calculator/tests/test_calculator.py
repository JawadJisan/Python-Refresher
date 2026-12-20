import pytest

from pyrefresh_testing import load_exercise

calc = load_exercise(__file__, "calculator")


def run_main(monkeypatch, capsys, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    calc.main()
    return capsys.readouterr().out


@pytest.mark.parametrize(
    ("a", "op", "b", "result"),
    [
        (2, "+", 3, 5),
        (2, "-", 3, -1),
        (4, "*", 2.5, 10),
        (4, "x", 2, 8),
        (7, "/", 2, 3.5),
        (9, "÷", 3, 3),
    ],
)
def test_calculate(a, op, b, result):
    assert calc.calculate(a, op, b) == result


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        calc.calculate(1, "/", 0)


def test_unknown_operator():
    with pytest.raises(ValueError, match="Unknown operator: %"):
        calc.calculate(1, "%", 2)


@pytest.mark.parametrize(
    ("x", "text"), [(6.0, "6"), (-2.0, "-2"), (0.1 + 0.2, "0.3"), (2 / 3, "0.6667"), (3.5, "3.5")]
)
def test_format_number(x, text):
    assert calc.format_number(x) == text


def test_main_happy_path(monkeypatch, capsys):
    assert run_main(monkeypatch, capsys, "7", "/", "2") == "= 3.5\n"


def test_main_whole_result(monkeypatch, capsys):
    assert run_main(monkeypatch, capsys, "3", "*", "2") == "= 6\n"


def test_main_divide_by_zero(monkeypatch, capsys):
    assert run_main(monkeypatch, capsys, "1", "/", "0") == "Can't divide by zero\n"


def test_main_unknown_operator(monkeypatch, capsys):
    assert run_main(monkeypatch, capsys, "1", "%", "2") == "Unknown operator: %\n"
