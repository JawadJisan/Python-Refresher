print(7 / 2, 6 / 2)       # 3.5 3.0   (always float)
print(7 // 2, -7 // 2)    # 3 -4      (floor, not truncate)
print(7 % 3, -7 % 3)      # 1 2       (sign follows the divisor)
print(2 ** 10)            # 1024
print(divmod(130, 60))    # (2, 10) -> 2 hours 10 minutes

count = 0
count += 1                # there is no count++
count *= 10
print(count)              # 10

print(round(2.5), round(3.5), round(2.675, 2))  # 2 4 2.67 (banker's rounding + float error)
print(0.1 + 0.2)          # 0.30000000000000004, same as JS
