n = 3
while n > 0:
    print(n)
    n -= 1
print("liftoff!")

# Unknown number of steps: how many years until money doubles at 7%?
balance, years = 100.0, 0
while balance < 200:
    balance *= 1.07
    years += 1
print(f"{years} years -> ${balance:.2f}")
