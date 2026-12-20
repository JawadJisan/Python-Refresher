"""Exercise 3 · Email-style quote"""

import textwrap


def quote_block(text, width):
    lines = textwrap.wrap(text, width - 2)
    return "\n".join("> " + line for line in lines)
