"""Ways to see what a value really is."""

import traceback

price = "42\n"                 # e.g. read from a file
qty = 3

print(price)                   # looks fine...
print(repr(price))             # ...but it's a string with a newline
print(f"{qty=}, {type(price)=}")

print(price * qty)             # str * int repeats the string, no error!
total = int(price) * qty       # int() ignores surrounding whitespace
print(f"{total=}")

assert total == 126, total     # documents what you believe

try:
    {"apples": 3}["pears"]
except KeyError:
    traceback.print_exc()      # full traceback, and the program keeps going

print("still running")
