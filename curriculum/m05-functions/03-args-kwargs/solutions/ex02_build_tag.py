"""Exercise 2 · HTML tags from keyword arguments"""


def tag(name, text, **attrs):
    parts = [name]
    for key, value in attrs.items():
        parts.append(f'{key.removesuffix("_")}="{value}"')
    return f"<{' '.join(parts)}>{text}</{name}>"
