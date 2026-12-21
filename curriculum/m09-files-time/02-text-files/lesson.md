---
title: Reading & writing text files
summary: "`with open(...)` and the modes r/w/a/x, always passing `encoding=\"utf-8\"`, reading line by line, and the classic bug in the original message.txt."
runtime: browser
originals: [basics__file.py, message.txt]
requires: [files-time/paths, advanced/context-managers]
---

## The idea

```python
with open("notes.txt", "w", encoding="utf-8") as f:   # w = write (truncates!)
    f.write("first line\n")

with open("notes.txt", "a", encoding="utf-8") as f:   # a = append
    f.write("another line\n")

with open("notes.txt", encoding="utf-8") as f:        # r = read (the default)
    for line in f:                                    # lazily, one line at a time
        print(line.rstrip("\n"))
```

| Mode | Meaning |
|---|---|
| `"r"` | read (error if missing) |
| `"w"` | write: **creates or empties** the file |
| `"a"` | append to the end (creates it if missing) |
| `"x"` | create, but fail if it already exists |
| add `"b"` | binary (`"rb"`, `"wb"`) for images and zips: bytes, not str |

- **Always pass `encoding="utf-8"`.** On Windows the default is often cp1252, so emoji and Bangla text crash or turn into garbage.
- `f.read()` reads the whole file. `f.readlines()` gives a list of lines, each **with `\n`**. Iterating over `f` is lazy, the best choice for big files.
- `write()` does **not add newlines**. That's why the original `message.txt` contains `I lover youI lover you` on one line.
- `print(..., file=f)` writes a line with a newline, if you prefer.
- One-liners: `Path("x.txt").read_text(encoding="utf-8")` and `.write_text(...)`.

## JS → Python

| Node | Python |
|---|---|
| `fs.readFileSync(p, "utf8")` | `Path(p).read_text(encoding="utf-8")` |
| `fs.writeFileSync(p, s)` | `Path(p).write_text(s, encoding="utf-8")` |
| `fs.appendFileSync(p, s)` | `open(p, "a", encoding="utf-8")` |
| `readline.createInterface` for streaming lines | `for line in open(p, encoding="utf-8"):` |
| `Buffer` | `bytes` (`"rb"` mode) |

## Examples

[▶ examples/notes.py](examples/notes.py)

## Common mistakes

- **Opening with `"w"` when you meant `"a"`.** The file is wiped the moment it's opened.
- **Forgetting `\n`.** Writes run together on one line.
- **No `encoding`.** That gives `UnicodeDecodeError: 'charmap' codec can't decode` on Windows.
- **Lines still have `\n`** when you compare them (`line == "done"` is never true). Use `line.rstrip("\n")` or `line.strip()`.
- **Reading a file after the `with` block** raises `ValueError: I/O operation on closed file`.

## Teach it

- Open `message.txt` from the originals and ask why it's all on one line. Fix the writer with `"\n"`.
- Demo `"w"` vs `"a"` with a counter file: run the script three times with each mode.
- Write a Bangla or emoji string without `encoding` on Windows, then with it. The bug only shows up on some machines, which is the worst kind.
