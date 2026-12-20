"""Exercise 4 · Tidy whitespace"""

import re


def tidy(text):
    return re.sub(r"\s+", " ", text).strip()
    # Regex-free alternative: return " ".join(text.split())
