class BankError(Exception):
    """Base class for every error this app raises."""


class InsufficientFunds(BankError):
    def __init__(self, balance, amount):
        super().__init__(f"tried to withdraw {amount}, balance is {balance}")
        self.shortfall = amount - balance


class AccountLocked(BankError):
    pass


def withdraw(balance, amount, locked=False):
    if locked:
        raise AccountLocked("account is locked")
    if amount > balance:
        raise InsufficientFunds(balance, amount)
    return balance - amount


for args in [(100, 30), (100, 500), (100, 10, True)]:
    try:
        print("new balance:", withdraw(*args))
    except InsufficientFunds as err:
        print(f"{err} (short by {err.shortfall})")
    except BankError as err:               # catches any other app error
        print(f"{type(err).__name__}: {err}")


def load_port(config):
    try:
        return int(config["port"])
    except (KeyError, ValueError) as err:
        raise BankError("invalid port in config") from err


try:
    load_port({"port": "eighty"})
except BankError as err:
    print(err, "| caused by:", repr(err.__cause__))
