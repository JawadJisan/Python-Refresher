"""Exercise 3 · Parse yes/no text"""


def to_bool(text):
    cleaned = text.strip().lower()
    if cleaned in ("true", "yes", "y", "1"):
        return True
    if cleaned in ("false", "no", "n", "0"):
        return False
    raise ValueError(f"Not a yes/no value: {text!r}")
