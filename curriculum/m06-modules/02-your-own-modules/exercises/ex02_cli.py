"""Exercise 2 · A command-line interface with argparse

Write `main(argv=None)` that parses command-line arguments with argparse and
RETURNS the greeting (it also prints it):

    positional  name            who to greet
    --greeting  TEXT            default "Hello"
    --shout                     flag: uppercase everything

    main(["Ada"])                              -> "Hello, Ada!"
    main(["Ada", "--greeting", "Hi"])          -> "Hi, Ada!"
    main(["Ada", "--shout"])                   -> "HELLO, ADA!"

argv=None means "use sys.argv[1:]": argparse does that for you when you
pass None to parse_args. Tests pass a list instead.
"""

import argparse


def main(argv=None):
    # TODO: build an ArgumentParser, parse argv, print and return the greeting
    pass


if __name__ == "__main__":
    main()
