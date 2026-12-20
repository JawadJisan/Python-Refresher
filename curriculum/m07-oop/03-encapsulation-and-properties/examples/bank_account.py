class Bank:
    def __init__(self, holder, deposit):
        self.holder = holder            # public
        self._branch = "Moon Branch"    # protected by convention
        self.__balance = deposit        # name-mangled to _Bank__balance

    def get_balance(self):
        return self.__balance


rafsan = Bank("Rafsan", 1000)
print(rafsan.get_balance(), rafsan._Bank__balance)   # "private", yet reachable
try:
    print(rafsan.__balance)
except AttributeError as err:
    print("AttributeError:", err)


class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance          # goes through the setter below!

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("balance can't be negative")
        self._balance = value

    @property
    def is_rich(self):                  # computed, read-only
        return self.balance >= 1_000_000


acct = Account("Ada", 500)
acct.balance += 250
print(acct.balance, acct.is_rich)
try:
    acct.balance = -1
except ValueError as err:
    print("ValueError:", err)
