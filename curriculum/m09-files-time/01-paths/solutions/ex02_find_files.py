"""Exercise 2 · Find files by extension"""

from pathlib import Path


def find_files(folder, suffix):
    root = Path(folder)
    return sorted(
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() == suffix.lower()
    )
