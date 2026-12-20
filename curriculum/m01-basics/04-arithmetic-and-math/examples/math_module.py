import math

print(math.sqrt(16))              # 4.0
print(math.ceil(4.1), math.floor(4.9))   # 5 4
print(math.pi)
print(math.hypot(3, 4))           # 5.0: length of the diagonal
print(math.isclose(0.1 + 0.2, 0.3))      # True: the right way to compare floats
print(math.prod([2, 3, 4]))       # 24

# Built-ins, no import needed
print(abs(-5), min(3, 1, 2), max([3, 1, 2]), sum([1, 2, 3]))
