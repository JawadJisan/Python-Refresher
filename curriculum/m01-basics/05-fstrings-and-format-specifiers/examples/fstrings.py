name = "Ada"
price = 1234.5
ratio = 0.256
order_id = 42

print(f"Hello {name}! You have {len(name)} letters in your name.")
print(f"Price: ${price:,.2f}")       # $1,234.50
print(f"Ratio: {ratio:.1%}")         # 25.6%
print(f"Order #{order_id:05d}")      # Order #00042
print(f"[{name:>8}] [{name:<8}] [{name:^8}]")
print(f"{price=}")                   # price=1234.5 (great for debugging)
print(f"{name!r} vs {name}")         # 'Ada' vs Ada
print(f"{{{name}}} in braces")       # {Ada}: doubled braces are literal
