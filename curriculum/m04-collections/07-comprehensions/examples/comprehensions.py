numbers = [5, 10, 15, 12, 35, 1, 5, 56, 8, 1, 23, 5]

odd_fives = [n for n in numbers if n % 2 == 1 and n % 5 == 0]    # filter
print(odd_fives)

clipped = [n if n < 20 else 20 for n in numbers]                 # transform
print(clipped)

players = ["sakib", "mushfiq", "mustafiz"]
ages = [37, 38, 29]
print({p: a for p, a in zip(players, ages)})                     # dict comp
print([(p, a) for p in players for a in ages][:4])              # nested: like two for loops
print({p[0] for p in players})                                   # set comp: {'s', 'm'}
print(sum(n * n for n in numbers if n < 10))                     # generator expression
