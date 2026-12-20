---
title: Number guessing game
summary: Guess the secret number with "too high / too low" hints. Input validation, a loop with a counter, and randomness you can test.
runtime: browser
skills: [functions, while loops, input validation, random, return values]
---

## Goal

The computer picks a number between 1 and 100, and the player guesses until they get it. Each guess gets a hint.

## Requirements

1. `parse_guess(text, low, high)` returns the guess as an `int`, or `None` if it isn't a whole number in `low..high` (inclusive). Ignore surrounding spaces.
2. `hint(guess, secret)` returns `"Too low!"`, `"Too high!"` or `"Correct!"`.
3. `play(secret, low=1, high=100)`:
   - Asks `"Guess (low-high): "` (for example `Guess (1-100): `) until the player is right.
   - An invalid entry prints `Please enter a whole number from <low> to <high>.` and does **not** count as a guess.
   - Prints the hint after each valid guess.
   - Finally prints `You got it in <n> guesses!` (`1 guess` when n is 1) and **returns n**.
4. `main(rng=random)` picks `rng.randint(1, 100)` and calls `play`.

## Example session

```text
Guess (1-100): fifty
Please enter a whole number from 1 to 100.
Guess (1-100): 50
Too high!
Guess (1-100): 25
Too low!
Guess (1-100): 37
Correct!
You got it in 3 guesses!
```

## Stretch goals

- Difficulty levels that change the range and allow a maximum number of guesses.
- Track the best score across rounds and offer "play again?".
- Warn when a guess is outside the range already ruled out by earlier hints.
