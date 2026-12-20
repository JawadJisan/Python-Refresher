---
title: Hangman
summary: Guess the word letter by letter before you run out of lives. Sets for guessed letters, a masked word, and game state kept in plain values.
runtime: browser
skills: [sets, strings, functions, while loops, input validation]
---

## Goal

The classic word game in the terminal, built from small testable functions.

## Requirements

1. `WORDS` is a list of at least 5 lowercase words.
2. `masked(word, guessed)` shows the guessed letters and `_` for the rest, separated by spaces: `masked("python", {"p", "o"})` → `"p _ _ _ o _"`.
3. `check_guess(word, guessed, text)` classifies a guess **without changing anything**. It returns one of:
   - `"invalid"`: not exactly one letter a–z
   - `"repeat"`: already guessed
   - `"hit"`: the letter is in the word
   - `"miss"`: it isn't
4. `is_solved(word, guessed)` returns `True` when every letter of the word has been guessed.
5. `play(word, lives=6)`:
   - Each turn prints `masked(...)` and `Lives: <n>`, then asks `"Guess a letter: "`. The guess is lowercased.
   - invalid → `Please type a single letter.`
   - repeat → `You already guessed <x>.`
   - hit → `Yes!`
   - miss → `No <x>.` and lose a life

   At the end it prints `You win! The word was <word>.` or `Out of lives. The word was <word>.` It returns `True` if the player won.
6. `main(rng=random)` plays a word picked with `rng.choice(WORDS)`.

## Example session

```text
_ _ _
Lives: 6
Guess a letter: c
Yes!
c _ _
Lives: 6
Guess a letter: x
No x.
c _ _
Lives: 5
Guess a letter: a
Yes!
c a _
Lives: 5
Guess a letter: t
Yes!
You win! The word was cat.
```

## Stretch goals

- Draw the hangman in ASCII art: a list of 7 strings indexed by lives lost.
- Allow guessing the whole word at once.
- Show the wrong letters guessed so far, sorted.
