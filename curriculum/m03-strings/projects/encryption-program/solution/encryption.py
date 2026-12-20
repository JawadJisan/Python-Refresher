"""Encryption program: reference solution."""

import random
import string

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase


def caesar(text, shift):
    s = shift % 26
    table = str.maketrans(LOWER + UPPER, LOWER[s:] + LOWER[:s] + UPPER[s:] + UPPER[:s])
    return text.translate(table)


def make_key(seed):
    letters = list(LOWER)
    random.Random(seed).shuffle(letters)
    return "".join(letters)


def substitute(text, key):
    return text.translate(str.maketrans(LOWER + UPPER, key + key.upper()))


def unsubstitute(text, key):
    return text.translate(str.maketrans(key + key.upper(), LOWER + UPPER))


def main():
    while True:
        mode = input("(e)ncrypt or (d)ecrypt? ").strip().lower()
        if mode in ("e", "d"):
            break
        print("Please type e or d.")
    text = input("Text: ")
    shift = int(input("Shift: "))
    result = caesar(text, shift if mode == "e" else -shift)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
