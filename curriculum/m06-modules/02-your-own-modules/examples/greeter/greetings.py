print(f"loading greetings... (__name__ = {__name__!r})")   # runs once, on first import


def greet(name):
    return f"Hello, {name}!"


def main():
    print(greet("world"))


if __name__ == "__main__":
    main()
