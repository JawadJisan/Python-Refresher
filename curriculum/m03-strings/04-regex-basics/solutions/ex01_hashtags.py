"""Exercise 1 · Hashtags"""

import re


def hashtags(text):
    return [tag.lower() for tag in re.findall(r"#(\w+)", text)]
