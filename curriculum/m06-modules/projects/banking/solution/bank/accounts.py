"""Accounts: open, deposit, withdraw. No printing in here: raise ValueError instead."""

MIN_WITHDRAW = 100
MAX_WITHDRAW = 100_000


def open_account(owner, balance=0):
    if balance < 0:
        raise ValueError("Opening balance can't be negative.")
    return {"owner": owner, "balance": balance, "history": []}


def deposit(account, amount):
    if amount <= 0:
        raise ValueError("Deposit must be positive.")
    account["balance"] += amount
    account["history"].append(("deposit", amount))


def withdraw(account, amount):
    if amount < MIN_WITHDRAW:
        raise ValueError(f"Minimum withdrawal is {MIN_WITHDRAW}.")
    if amount > MAX_WITHDRAW:
        raise ValueError(f"Maximum withdrawal is {MAX_WITHDRAW}.")
    if amount > account["balance"]:
        raise ValueError("Insufficient funds.")
    account["balance"] -= amount
    account["history"].append(("withdraw", amount))
