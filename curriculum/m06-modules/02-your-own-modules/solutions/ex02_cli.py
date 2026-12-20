"""Exercise 2 · A command-line interface with argparse"""

import argparse


def main(argv=None):
    parser = argparse.ArgumentParser(description="Greet someone.")
    parser.add_argument("name", help="who to greet")
    parser.add_argument("--greeting", default="Hello")
    parser.add_argument("--shout", action="store_true")
    args = parser.parse_args(argv)
    text = f"{args.greeting}, {args.name}!"
    if args.shout:
        text = text.upper()
    print(text)
    return text


if __name__ == "__main__":
    main()
