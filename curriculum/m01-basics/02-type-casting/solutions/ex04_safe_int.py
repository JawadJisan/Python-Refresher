"""Exercise 4 · Convert, or fall back"""


def safe_int(text, default=0):
    cleaned = text.strip()
    if cleaned.removeprefix("-").isdigit():
        return int(cleaned)
    return default
