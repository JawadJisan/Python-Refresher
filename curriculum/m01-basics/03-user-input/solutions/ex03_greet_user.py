"""Exercise 3 · A real input() program"""


def main():
    name = input("What's your name? ").strip().title()
    age = int(input("How old are you? "))
    print(f"Hello, {name}! Next year you'll be {age + 1}.")
