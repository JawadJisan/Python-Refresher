"""Exercise 3 · Organise a downloads folder"""

from pathlib import Path


def organize(folder):
    folder = Path(folder)
    moved = {}
    for path in list(folder.iterdir()):
        if not path.is_file():
            continue
        target_name = path.suffix[1:].lower() or "other"
        target = folder / target_name
        target.mkdir(exist_ok=True)
        path.rename(target / path.name)
        moved[target_name] = moved.get(target_name, 0) + 1
    return moved
