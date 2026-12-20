"""Exercise 3 · Class-level defaults

Write `Account` with class attributes MIN_WITHDRAW = 100 and
MAX_WITHDRAW = 100_000 (the limits from the original bank.py), plus
instance attributes owner and balance.

`withdraw(amount)` returns the new balance, or raises ValueError when the
amount is outside the limits or more than the balance. Read the limits
through self (self.MIN_WITHDRAW), so a subclass or a single account can
override them:

    vip = Account("Ada", 10_000); vip.MIN_WITHDRAW = 10
    vip.withdraw(50) -> 9950
"""


class Account:
    pass  # TODO
