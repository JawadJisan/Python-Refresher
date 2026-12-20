import importlib

import pytest

from pyrefresh_testing import load_exercise

# Test each file on its own, so accounts.py tests pass before __init__.py and main.py are done.
bank = load_exercise(__file__, "bank")
accounts = importlib.import_module(f"{bank.__name__}.accounts")
statements = importlib.import_module(f"{bank.__name__}.statements")


@pytest.fixture
def app():
    return load_exercise(__file__, "main")


def test_package_api():
    assert sorted(bank.__all__) == [
        "MAX_WITHDRAW",
        "MIN_WITHDRAW",
        "deposit",
        "format_money",
        "open_account",
        "statement",
        "withdraw",
    ]
    assert (bank.MIN_WITHDRAW, bank.MAX_WITHDRAW) == (100, 100_000)


def test_open_account():
    assert accounts.open_account("Ada", 50) == {"owner": "Ada", "balance": 50, "history": []}
    assert accounts.open_account("Bo")["balance"] == 0
    with pytest.raises(ValueError, match="can't be negative"):
        accounts.open_account("Cy", -1)


def test_deposit():
    acct = accounts.open_account("Ada")
    accounts.deposit(acct, 1000)
    assert acct["balance"] == 1000
    assert acct["history"] == [("deposit", 1000)]
    with pytest.raises(ValueError, match="Deposit must be positive."):
        accounts.deposit(acct, 0)


@pytest.mark.parametrize(
    ("amount", "message"),
    [
        (25, "Minimum withdrawal is 100."),
        (200_000, "Maximum withdrawal is 100000."),
        (20_000, "Insufficient funds."),
    ],
)
def test_withdraw_rules(amount, message):
    acct = accounts.open_account("Ada", 10_000)
    with pytest.raises(ValueError, match=message):
        accounts.withdraw(acct, amount)
    assert acct["balance"] == 10_000
    assert acct["history"] == []


def test_withdraw_ok():
    acct = accounts.open_account("Ada", 10_000)
    accounts.withdraw(acct, 500)
    assert acct["balance"] == 9_500
    assert acct["history"] == [("withdraw", 500)]


def test_format_money():
    assert statements.format_money(1234.5) == "$1,234.50"
    assert statements.format_money(0) == "$0.00"


def test_statement():
    acct = accounts.open_account("Ada", 10_000)
    accounts.deposit(acct, 1000)
    accounts.withdraw(acct, 500)
    assert statements.statement(acct) == (
        "Statement for Ada\n+$1,000.00 deposit\n-$500.00 withdraw\nBalance: $10,500.00"
    )


@pytest.mark.parametrize(
    ("text", "expected"),
    [("500", 500), (" 12.345 ", 12.35), ("0", None), ("-5", None), ("lots", None)],
)
def test_parse_amount(app, text, expected):
    assert app.parse_amount(text) == expected


def test_main_imports_quietly(capsys):
    load_exercise(__file__, "main")
    assert capsys.readouterr().out == ""


def test_session(app, monkeypatch, capsys):
    replies = iter(["3", "25", "3", "500", "2", "abc", "9", "1", "4", "5"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    app.run(accounts.open_account("You", 10_000))
    menu = app.MENU + "\n"
    assert capsys.readouterr().out == (
        menu
        + "Error: Minimum withdrawal is 100.\n"
        + menu
        + menu
        + "Please enter a positive number.\n"
        + menu
        + "Unknown option.\n"
        + menu
        + "Balance: $9,500.00\n"
        + menu
        + "Statement for You\n-$500.00 withdraw\nBalance: $9,500.00\n"
        + menu
        + "Goodbye!\n"
    )
