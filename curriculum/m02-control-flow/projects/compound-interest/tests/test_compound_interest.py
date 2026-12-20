from pyrefresh_testing import load_exercise

ci = load_exercise(__file__, "compound_interest")


def feed(monkeypatch, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))


def test_future_value_yearly():
    assert ci.future_value(1000, 5, 10) == 1628.89


def test_future_value_monthly():
    assert ci.future_value(1000, 12, 1, per_year=12) == 1126.83


def test_zero_years():
    assert ci.future_value(500, 5, 0) == 500


def test_growth_table():
    assert ci.growth_table(1000, 5, 3) == [(1, 1050.0), (2, 1102.5), (3, 1157.63)]


def test_ask_positive_retries(monkeypatch, capsys):
    feed(monkeypatch, "five", "-5", "0", "2.5")
    assert ci.ask_positive("Rate: ") == 2.5
    assert capsys.readouterr().out == (
        "Please enter a number.\nMust be greater than zero.\nMust be greater than zero.\n"
    )


def test_main(monkeypatch, capsys):
    feed(monkeypatch, "1000", "5", "2")
    ci.main()
    assert capsys.readouterr().out == (
        "Year 1: $1,050.00\nYear 2: $1,102.50\nBalance after 2 years: $1,102.50\n"
    )
