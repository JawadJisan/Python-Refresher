import sys

print("__name__ is", repr(__name__))
print("arguments:", sys.argv[1:])

if __name__ == "__main__":
    print("I was run directly, so this block runs.")
