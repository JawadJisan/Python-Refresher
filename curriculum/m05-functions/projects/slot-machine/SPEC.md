---
title: Slot machine
summary: Bet, spin three reels, get paid. Weighted random picks, a payout table, and a balance that functions return instead of mutating a global.
runtime: browser
skills: [functions, dicts, random.choices, validation, return values]
---

## Goal

A terminal slot machine. Start with $100, bet each spin, and stop when you quit or go broke.

## Requirements

1. `SYMBOLS = {"🍒": 6, "🍉": 4, "🍋": 3, "🔔": 2, "⭐": 1}` maps each symbol to its **weight**. Rarer symbols show up less.
2. `PAYOUTS = {"🍒": 3, "🍉": 4, "🍋": 5, "🔔": 10, "⭐": 20}` is the multiplier for three of a kind.
3. `spin(rng=random)` returns a list of 3 symbols picked with `rng.choices(list(SYMBOLS), weights=list(SYMBOLS.values()), k=3)`.
4. `payout(row, bet)`:
   - three of a kind pays `bet × PAYOUTS[symbol]`
   - exactly two 🍒 anywhere pays `bet × 1` (you get your stake back)
   - anything else pays `0`
5. `parse_bet(text, balance)` returns an int bet between 1 and the balance, or `None`.
6. `play(balance=100, rng=random)`:
   - Loops while the balance is above 0. It asks `"Bet (q to quit): "`, and `q` stops.
   - A bad bet prints `Bet a whole number from 1 to <balance>.`
   - Each spin prints the row joined by `" | "`, then `You won $<x>!` or `No win.`, then `Balance: $<n>`.
   - When the balance hits 0 it prints `You're out of money.` It always ends by printing `Thanks for playing! Final balance: $<n>` and returns the final balance.

## Example session

```text
Bet (q to quit): 10
🍒 | 🍋 | 🍒
You won $10!
Balance: $100
Bet (q to quit): 10
🔔 | 🔔 | 🔔
You won $100!
Balance: $190
Bet (q to quit): q
Thanks for playing! Final balance: $190
```

## Stretch goals

- Bet across several pay lines: a 3×3 grid, paying on each row.
- Track the biggest win and the number of spins.
- Simulate 100,000 spins to estimate the machine's house edge. Is it fair?
