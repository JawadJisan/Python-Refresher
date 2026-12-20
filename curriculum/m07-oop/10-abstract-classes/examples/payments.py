from abc import ABC, abstractmethod
from collections.abc import Iterable, Mapping


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount): ...

    def receipt(self, amount):
        return f"Paid {amount} via {type(self).__name__}: {self.pay(amount)}"


class Card(PaymentMethod):
    def pay(self, amount):
        return "card charged"


class MobileWallet(PaymentMethod):
    def pay(self, amount):
        return "wallet debited"


class Cash(PaymentMethod):          # forgot to implement pay()
    pass


for method in (Card(), MobileWallet()):
    print(method.receipt(500))

for cls in (PaymentMethod, Cash):
    try:
        cls()
    except TypeError as err:
        print("TypeError:", err)

print(isinstance([1, 2], Iterable), isinstance({}, Mapping), isinstance("x", Mapping))
