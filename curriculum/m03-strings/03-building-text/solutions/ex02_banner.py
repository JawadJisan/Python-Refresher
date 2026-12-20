"""Exercise 2 · Banner"""


def banner(text, width):
    border = "*" * width
    middle = "*" + text.center(width - 2) + "*"
    return "\n".join([border, middle, border])
