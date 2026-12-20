"""Exercise 3 · A tiny grep"""


def grep(path, word):
    matches = []
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, start=1):
            if word.lower() in line.lower():
                matches.append((number, line.rstrip("\n")))
    return matches
