---
title: Paths with pathlib
summary: "`Path` objects instead of string juggling: joining with `/`, names and suffixes, listing and globbing folders, and creating directories safely on every OS."
runtime: browser
requires: [modules/imports, strings/string-methods]
---

## The idea

```python
from pathlib import Path

root = Path("project")
config = root / "config" / "settings.json"     # join with / (works on Windows too)
config.name        # "settings.json"
config.stem        # "settings"
config.suffix      # ".json"
config.parent      # Path("project/config")
config.exists()    # True / False
```

- `Path.cwd()` is the current folder and `Path.home()` is the user's home. `Path(__file__).parent` is **the folder of this script**, which is the reliable way to find files that ship next to your code.
- Directories:
  - `folder.mkdir(parents=True, exist_ok=True)` creates one, like `mkdir -p`
  - `folder.iterdir()` lists its entries
  - `folder.glob("*.csv")` matches files, and `rglob` searches recursively
- Files, as a quick preview of the next lesson:
  - `path.read_text(encoding="utf-8")` and `path.write_text(text, encoding="utf-8")`
  - `path.unlink(missing_ok=True)` deletes a file
  - `path.rename(new)` moves or renames it
- `os` and `os.path` are the older API (`os.path.join`, `os.listdir`). You'll see them in older code, and `os.environ` is still the way to read environment variables (M10).
- **Relative paths are relative to the current working directory**, not to the script. That's why "file not found" happens when you run the same script from a different folder.

## JS → Python

| Node | Python |
|---|---|
| `path.join(a, "b", "c.txt")` | `Path(a) / "b" / "c.txt"` |
| `path.basename(p)` / `path.extname(p)` | `p.name` / `p.suffix` |
| `path.dirname(p)` | `p.parent` |
| `__dirname` | `Path(__file__).parent` |
| `fs.existsSync(p)` | `p.exists()` |
| `fs.mkdirSync(p, { recursive: true })` | `p.mkdir(parents=True, exist_ok=True)` |
| `fs.readdirSync(p)` | `list(p.iterdir())` |
| `glob("**/*.js")` | `p.rglob("*.js")` |

## Examples

[▶ examples/paths.py](examples/paths.py)

## Common mistakes

- **Building paths with `+` and `"\\"`.** That breaks on macOS and Linux. Use `/` with Path objects.
- **`open("data.csv")` that works from one folder but not another.** Anchor it: `Path(__file__).parent / "data.csv"`.
- **`mkdir()` without `exist_ok=True`** fails the second time with `FileExistsError`.
- **Windows backslashes in normal strings:** `"C:\new\table.csv"` contains `\n` and `\t`. Use `Path("C:/new/table.csv")` or a raw string.

## Teach it

- Print `Path.cwd()` and `Path(__file__).parent`, then run the script from two different folders. The difference explains half of all "file not found" bugs.
- Rewrite a Node `path.join` + `fs.readdirSync` snippet in pathlib. It's shorter and reads left to right.
- Glob for every `.py` file in this repo with `Path(".").rglob("*.py")` and count them.
