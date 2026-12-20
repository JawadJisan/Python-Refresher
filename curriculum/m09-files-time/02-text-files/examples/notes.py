from pathlib import Path

path = Path("message.txt")

with open(path, "w", encoding="utf-8") as f:      # creates / truncates
    f.write("I love Python")                     # no newline added...
    f.write("I love Python\n")                   # ...so these run together

with open(path, "a", encoding="utf-8") as f:
    print("appended line", file=f)               # print adds the \n
    f.write("ভালোবাসা ❤\n")                        # utf-8 handles any text

with open(path, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, repr(line))                # note the trailing \n

print(path.read_text(encoding="utf-8").splitlines())
path.unlink()
