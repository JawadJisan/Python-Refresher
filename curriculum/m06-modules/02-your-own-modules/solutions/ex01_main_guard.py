"""Exercise 1 · Add the __main__ guard"""


def greet(name):
    return f"Hello, {name}!"


def main():
    print(greet("world"))


if __name__ == "__main__":
    main()
