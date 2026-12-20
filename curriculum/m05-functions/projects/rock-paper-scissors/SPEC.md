---
title: Rock paper scissors
summary: Best-of-N against the computer. A rules table in a dict, input shortcuts, and a running score.
runtime: browser
skills: [dicts as lookup tables, functions, random.choice, loops]
---

## Goal

Play rock-paper-scissors against the computer until someone wins the match.

## Requirements

1. `BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}`: each key beats its value.
2. `normalize(text)` accepts `rock`, `paper` or `scissors`, or the shortcuts `r`, `p` and `s`, in any case and with spaces around them. It returns the full name, or `None`.
3. `judge(player, computer)` returns `"player"`, `"computer"` or `"tie"`. It must use the `BEATS` table, not a chain of nine `if`s.
4. `play_match(wins_needed=2, rng=random)` loops until one side has `wins_needed` wins. Each round:
   - Asks `"rock, paper or scissors? "`. An invalid answer prints `Try r, p or s.` and asks again.
   - The computer picks with `rng.choice(list(BEATS))`.
   - It prints `Computer chose <x>. <result>`, where the result is `You win this round!`, `Computer wins this round!` or `It's a tie!`.
   - It then prints the score: `Score: you <a> - <b> computer`.

   At the end it prints `You won the match!` or `Computer won the match!` and returns `"player"` or `"computer"`.

## Example session

```text
rock, paper or scissors? r
Computer chose scissors. You win this round!
Score: you 1 - 0 computer
rock, paper or scissors? lizard
Try r, p or s.
rock, paper or scissors? p
Computer chose paper. It's a tie!
Score: you 1 - 0 computer
...
You won the match!
```

## Stretch goals

- Add lizard and Spock. If `BEATS` maps each move to a **set** of moves it beats, `judge` doesn't change at all.
- Make the computer "learn" by picking whatever beats your most common move (`Counter`).
