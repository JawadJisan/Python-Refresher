"""Slot machine: see SPEC.md for the details."""

import random

SYMBOLS = {"🍒": 6, "🍉": 4, "🍋": 3, "🔔": 2, "⭐": 1}
PAYOUTS = {"🍒": 3, "🍉": 4, "🍋": 5, "🔔": 10, "⭐": 20}


def spin(rng=random):
    # TODO
    pass


def payout(row, bet):
    # TODO
    pass


def parse_bet(text, balance):
    # TODO
    pass


def play(balance=100, rng=random):
    # TODO: return the final balance
    pass


if __name__ == "__main__":
    play()
