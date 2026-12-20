"""Exercise 1 · Scoreboard lines"""


def scoreboard(names, scores):
    lines = []
    for i, (name, score) in enumerate(zip(names, scores), start=1):
        lines.append(f"{i}. {name} - {score}")
    return lines
