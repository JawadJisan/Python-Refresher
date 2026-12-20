"""Exercise 4 · Split a filename"""


def split_filename(name):
    stem, *ext = name.rsplit(".", 1)
    return stem, ext[0] if ext else ""
