"""Exercise 4 · Censor words"""


def censor(text, banned):
    banned_lower = [b.lower() for b in banned]
    words = text.split(" ")
    for i, word in enumerate(words):
        if word.lower() in banned_lower:
            words[i] = "*" * len(word)
    return " ".join(words)
