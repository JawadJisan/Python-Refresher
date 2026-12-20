"""Exercise 3 · Organise a downloads folder

Write `organize(folder)` that moves every FILE directly inside `folder` into
a subfolder named after its extension without the dot, lowercased
("photo.JPG" -> "jpg/photo.JPG"). Files with no extension go to "other".
Create subfolders as needed (exist_ok). Return a dict of
{subfolder: number of files moved}.

    downloads/a.pdf, b.PDF, c.png, Makefile
    -> {"pdf": 2, "png": 1, "other": 1}
"""

from pathlib import Path


def organize(folder):
    # TODO
    pass
