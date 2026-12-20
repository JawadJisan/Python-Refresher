"""Number guessing game: reference solution."""

import random


def parse_guess(text, low, high):
    text = text.strip()
    if not text.lstrip("-").isdigit():
        return None
    guess = int(text)
    return guess if low <= guess <= high else None


def hint(guess, secret):
    if guess < secret:
        return "Too low!"
    if guess > secret:
        return "Too high!"
    return "Correct!"


def play(secret, low=1, high=100):
    guesses = 0
    while True:
        guess = parse_guess(input(f"Guess ({low}-{high}): "), low, high)
        if guess is None:
            print(f"Please enter a whole number from {low} to {high}.")
            continue
        guesses += 1
        result = hint(guess, secret)
        print(result)
        if result == "Correct!":
            break
    word = "guess" if guesses == 1 else "guesses"
    print(f"You got it in {guesses} {word}!")
    return guesses


def main(rng=random):
    play(rng.randint(1, 100))


if __name__ == "__main__":
    main()
