"""Hangman: see SPEC.md for the details."""

import random
import string

WORDS = []  # TODO: at least 5 lowercase words


def masked(word, guessed):
    # TODO
    pass


def check_guess(word, guessed, text):
    # TODO: "invalid" | "repeat" | "hit" | "miss"
    pass


def is_solved(word, guessed):
    # TODO
    pass


def play(word, lives=6):
    # TODO: return True if the player won
    pass


def main(rng=random):
    # TODO
    pass


if __name__ == "__main__":
    main()
