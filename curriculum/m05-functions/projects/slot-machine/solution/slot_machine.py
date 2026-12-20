"""Slot machine: reference solution."""

import random

SYMBOLS = {"🍒": 6, "🍉": 4, "🍋": 3, "🔔": 2, "⭐": 1}
PAYOUTS = {"🍒": 3, "🍉": 4, "🍋": 5, "🔔": 10, "⭐": 20}


def spin(rng=random):
    return rng.choices(list(SYMBOLS), weights=list(SYMBOLS.values()), k=3)


def payout(row, bet):
    if len(set(row)) == 1:
        return bet * PAYOUTS[row[0]]
    if row.count("🍒") == 2:
        return bet
    return 0


def parse_bet(text, balance):
    text = text.strip()
    if text.isdigit() and 1 <= int(text) <= balance:
        return int(text)
    return None


def play(balance=100, rng=random):
    while balance > 0:
        text = input("Bet (q to quit): ").strip().lower()
        if text == "q":
            break
        bet = parse_bet(text, balance)
        if bet is None:
            print(f"Bet a whole number from 1 to {balance}.")
            continue
        row = spin(rng)
        win = payout(row, bet)
        balance = balance - bet + win
        print(" | ".join(row))
        print(f"You won ${win}!" if win else "No win.")
        print(f"Balance: ${balance}")
    else:
        print("You're out of money.")
    print(f"Thanks for playing! Final balance: ${balance}")
    return balance


if __name__ == "__main__":
    play()
