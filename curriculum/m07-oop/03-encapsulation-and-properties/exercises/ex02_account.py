"""Exercise 2 · A protected balance

Write `Account(owner, balance=0)` where `balance` is a READ-ONLY property
backed by `self._balance`. Money only moves through methods:

    deposit(amount)    amount must be > 0 (else ValueError); returns new balance
    withdraw(amount)   amount must be > 0 and <= balance (else ValueError)

    acct = Account("Ada", 100); acct.deposit(50) -> 150
    acct.balance = 1_000_000   -> AttributeError (no setter!)
"""


class Account:
    pass  # TODO
