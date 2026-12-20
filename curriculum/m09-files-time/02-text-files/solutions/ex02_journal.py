"""Exercise 2 · An append-only journal"""

from pathlib import Path


def read_entries(path):
    path = Path(path)
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        return [line.rstrip("\n").split(". ", 1)[1] for line in f if line.strip()]


def add_entry(path, text):
    number = len(read_entries(path)) + 1
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(f"{number}. {text}\n")
