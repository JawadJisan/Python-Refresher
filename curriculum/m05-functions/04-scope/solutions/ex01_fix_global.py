"""Exercise 1 · Pass in, return out"""


def buy(balance, price):
    if price > balance:
        raise ValueError("insufficient funds")
    return balance - price
