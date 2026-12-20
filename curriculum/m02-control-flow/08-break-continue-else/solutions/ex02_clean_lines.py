"""Exercise 2 · Skip blanks and comments"""


def clean_lines(lines):
    result = []
    for line in lines:
        text = line.strip()
        if not text or text.startswith("#"):
            continue
        result.append(text)
    return result
