"""Exercise 4 · Ask until valid"""


def ask_age():
    while True:
        text = input("Age: ").strip()
        if text.isdigit() and int(text) <= 120:
            return int(text)
        print("Please enter a whole number from 0 to 120.")
