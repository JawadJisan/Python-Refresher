"""Exercise 1 · Pass in, return out

`buy` uses a global and crashes with UnboundLocalError. Rewrite it as a pure
function: `buy(balance, price)` returns the new balance. If the price is
more than the balance, raise ValueError("insufficient funds") and change
nothing.

    buy(5000, 1000) -> 4000
    buy(50, 100)    -> ValueError
"""

balance = 5000


def buy(price):  # TODO: take the balance as a parameter, return the new balance
    balance = balance - price
