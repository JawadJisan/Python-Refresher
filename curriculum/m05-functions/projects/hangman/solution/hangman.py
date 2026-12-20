"""Hangman: reference solution."""

import random
import string

WORDS = ["python", "variable", "function", "module", "keyword", "iterator", "decorator"]


def masked(word, guessed):
    return " ".join(ch if ch in guessed else "_" for ch in word)


def check_guess(word, guessed, text):
    if len(text) != 1 or text not in string.ascii_lowercase:
        return "invalid"
    if text in guessed:
        return "repeat"
    return "hit" if text in word else "miss"


def is_solved(word, guessed):
    return set(word) <= guessed


def play(word, lives=6):
    guessed = set()
    while lives > 0 and not is_solved(word, guessed):
        print(masked(word, guessed))
        print(f"Lives: {lives}")
        letter = input("Guess a letter: ").strip().lower()
        result = check_guess(word, guessed, letter)
        if result == "invalid":
            print("Please type a single letter.")
            continue
        if result == "repeat":
            print(f"You already guessed {letter}.")
            continue
        guessed.add(letter)
        if result == "hit":
            print("Yes!")
        else:
            print(f"No {letter}.")
            lives -= 1
    won = is_solved(word, guessed)
    if won:
        print(f"You win! The word was {word}.")
    else:
        print(f"Out of lives. The word was {word}.")
    return won


def main(rng=random):
    play(rng.choice(WORDS))


if __name__ == "__main__":
    main()
