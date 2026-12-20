values = [0, 0.0, "", "0", " ", [], [0], {}, None, False, "False"]
for v in values:
    print(repr(v).ljust(8), "->", bool(v))

cart = []
if not cart:                 # empty list is falsy (unlike JS!)
    print("Your cart is empty")
