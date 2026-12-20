s = "Python"
print(s[0], s[-1])        # P n
print(s[:2], s[2:])       # Py thon
print(s[-3:])             # hon (last 3)
print(s[::2])             # Pto (every second char)
print(s[::-1])            # nohtyP (reversed)
print(s[1:100], repr(s[10:]))   # ython ''  (slices never raise)

card = "4111111111111234"
print("*" * (len(card) - 4) + card[-4:])
