"""Exercise 2 · Find files by extension

Write `find_files(folder, suffix)` that returns the sorted list of file paths
under `folder` (recursively) whose suffix matches `suffix` (case-insensitive),
as POSIX strings RELATIVE to folder. Directories are never included.

    find_files(Path("site"), ".PY") -> ["app/main.py", "tools/build.py"]
"""

from pathlib import Path


def find_files(folder, suffix):
    # TODO: Path(folder).rglob("*"), .is_file(), .suffix.lower(), .relative_to(...).as_posix()
    pass
