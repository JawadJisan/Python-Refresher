"""Exercise 1 · Read a file and count"""


def file_stats(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    return {"lines": len(text.splitlines()), "words": len(text.split()), "chars": len(text)}
