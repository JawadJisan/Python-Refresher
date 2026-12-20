for n in range(1, 4):
    print(n, "is", "even" if n % 2 == 0 else "odd")

for count in [0, 1, 2]:
    print(f"{count} item{'' if count == 1 else 's'}")

balance = -40
print(max(0, balance))              # 0: never show a negative balance

volume = 140
print(max(0, min(volume, 100)))     # 100: clamp into 0..100
