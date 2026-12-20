bad = [[0] * 3] * 3            # ONE row, three references
bad[0][0] = "X"
print(bad)                     # X appears in every row!

good = [[0] * 3 for _ in range(3)]
good[0][0] = "X"
print(good)

grid = [[1, 2, 3],
        [4, 5, 6]]
print(grid[1][2], len(grid), len(grid[0]))
for r, row in enumerate(grid):
    for c, value in enumerate(row):
        print(f"({r},{c})={value}", end="  ")
    print()

print([list(col) for col in zip(*grid)])     # transpose
print([x for row in grid for x in row])      # flatten
