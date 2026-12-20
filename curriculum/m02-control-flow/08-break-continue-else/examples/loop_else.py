def check(numbers):
    for n in numbers:
        if n < 0:
            print("found a negative:", n)
            break
    else:                                  # "no break"
        print("all non-negative:", numbers)


check([3, 1, -4, 1])
check([3, 1, 4])
check([])                                  # else runs: nothing broke the loop


def find(grid, target):                    # escaping nested loops: return
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value == target:
                return r, c
    return None


print(find([[1, 2], [3, 4]], 3))           # (1, 0)
