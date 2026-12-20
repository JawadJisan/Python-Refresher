menu = [("Tea", 3.5), ("Coffee", 12), ("Extra large caramel macchiato", 6.75)]

name_w = max(len(name) for name, _ in menu)
price_w = max(len(f"{price:.2f}") for _, price in menu)

lines = []
for name, price in menu:
    lines.append(f"{name:<{name_w}}  {price:>{price_w}.2f}")
lines.append("=" * (name_w + 2 + price_w))
print("\n".join(lines))

print("Python".center(20, "*"))
print("7".zfill(3), "ok".ljust(6) + "|", "ok".rjust(6))
