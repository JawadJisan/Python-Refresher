print(int("42") + 1)          # 43
print(float("3.5") * 2)       # 7.0
print(str(99) + " bottles")   # "99 bottles"
print(int(3.99))              # 3  (truncates)
print(round(3.99))            # 4
print(int("  7 \n"))          # 7  (whitespace is ignored)
print(int(float("3.5")))      # 3

# Numbers mix freely...
print(1 + 2.5)                # 3.5
# ...strings and numbers don't:
try:
    print("5" + 2)
except TypeError as error:
    print("TypeError:", error)

# And this is not multiplication, it's repetition:
print("5" * 2)                # "55"

try:
    int("42px")
except ValueError as error:
    print("ValueError:", error)
