"""Exercise 3 · Class-level defaults"""


class Account:
    MIN_WITHDRAW = 100
    MAX_WITHDRAW = 100_000

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if not self.MIN_WITHDRAW <= amount <= self.MAX_WITHDRAW:
            raise ValueError("amount outside the withdrawal limits")
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
        return self.balance
