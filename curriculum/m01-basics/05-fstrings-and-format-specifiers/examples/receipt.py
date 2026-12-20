items = [("Coffee", 3.5), ("Croissant", 2.25), ("Orange juice", 4.0)]

width = 24
print(f"{'RECEIPT':^{width}}")       # specs can use variables too!
print("-" * width)
total = 0
for item, cost in items:
    print(f"{item:.<16}{cost:>8.2f}")
    total += cost
print("-" * width)
print(f"{'TOTAL':<16}{total:>8.2f}")
