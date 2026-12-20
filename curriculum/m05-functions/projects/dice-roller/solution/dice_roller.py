"""Dice roller: reference solution."""

import random

TOP = "┌───────┐"
BOTTOM = "└───────┘"
FACES = {
    1: ["│       │", "│   ●   │", "│       │"],
    2: ["│ ●     │", "│       │", "│     ● │"],
    3: ["│ ●     │", "│   ●   │", "│     ● │"],
    4: ["│ ●   ● │", "│       │", "│ ●   ● │"],
    5: ["│ ●   ● │", "│   ●   │", "│ ●   ● │"],
    6: ["│ ●   ● │", "│ ●   ● │", "│ ●   ● │"],
}


def roll(n, rng=random):
    return [rng.randint(1, 6) for _ in range(n)]


def die_lines(value):
    if value not in FACES:
        raise ValueError(f"a die can't show {value}")
    return [TOP, *FACES[value], BOTTOM]


def render(values):
    dice = [die_lines(v) for v in values]
    return "\n".join(" ".join(parts) for parts in zip(*dice))


def parse_count(text):
    text = text.strip()
    if text.isdigit() and 1 <= int(text) <= 10:
        return int(text)
    return None


def main(rng=random):
    while (count := parse_count(input("How many dice? "))) is None:
        print("Enter a number from 1 to 10.")
    values = roll(count, rng)
    print(render(values))
    print(f"Total: {sum(values)}")


if __name__ == "__main__":
    main()
