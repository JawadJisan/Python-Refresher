"""Rock paper scissors: reference solution."""

import random

BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
SHORTCUTS = {"r": "rock", "p": "paper", "s": "scissors"}
MESSAGES = {
    "player": "You win this round!",
    "computer": "Computer wins this round!",
    "tie": "It's a tie!",
}


def normalize(text):
    text = text.strip().lower()
    if text in BEATS:
        return text
    return SHORTCUTS.get(text)


def judge(player, computer):
    if player == computer:
        return "tie"
    return "player" if BEATS[player] == computer else "computer"


def ask_move():
    while True:
        move = normalize(input("rock, paper or scissors? "))
        if move:
            return move
        print("Try r, p or s.")


def play_match(wins_needed=2, rng=random):
    scores = {"player": 0, "computer": 0}
    while max(scores.values()) < wins_needed:
        player = ask_move()
        computer = rng.choice(list(BEATS))
        result = judge(player, computer)
        if result != "tie":
            scores[result] += 1
        print(f"Computer chose {computer}. {MESSAGES[result]}")
        print(f"Score: you {scores['player']} - {scores['computer']} computer")
    winner = "player" if scores["player"] == wins_needed else "computer"
    print("You won the match!" if winner == "player" else "Computer won the match!")
    return winner


if __name__ == "__main__":
    play_match()
