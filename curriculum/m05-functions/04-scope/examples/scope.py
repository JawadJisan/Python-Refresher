balance = 5000                          # global


def show():
    print("reading a global is fine:", balance)


def buy_broken(price):
    try:
        balance = balance - price  # noqa: F823, F841  assignment makes `balance` LOCAL
    except UnboundLocalError as err:
        print("UnboundLocalError:", err)


def buy(current, price):                # the fix: pass in, return out
    return current - price


show()
buy_broken(1000)
balance = buy(balance, 1000)
print("after buying:", balance)

for i in range(3):  # noqa: B007
    pass
print("loop variable still exists:", i)   # no block scope
