---
title: Regex basics
summary: The `re` module for searching, extracting and replacing patterns. Raw strings, groups, and when a plain string method is enough.
runtime: browser
requires: [strings/string-methods]
---

## The idea

Regex syntax is almost the same as JavaScript's. What's different is the **API**: there's no `/literal/` syntax. You pass pattern strings to functions in the `re` module, and you should **always use raw strings** (`r"\d+"`) so backslashes reach the regex engine untouched.

| Function | Returns | Use it to |
|---|---|---|
| `re.search(p, s)` | first `Match` or `None` | "is it anywhere in here?" |
| `re.fullmatch(p, s)` | `Match` or `None` | validate a **whole** string |
| `re.findall(p, s)` | list of strings (or tuples of groups) | extract every match |
| `re.sub(p, repl, s)` | new string | replace (repl can use `\1`) |
| `re.split(p, s)` | list | split on a pattern |

```python
m = re.search(r"(\d{4})-(\d{2})", "due 2026-12")
if m:                          # always check for None first
    m.group(0), m.group(1)     # '2026-12', '2026'
```

- Named groups: `(?P<year>\d{4})`, then `m["year"]`.
- Flags: `re.IGNORECASE` (or `re.I`), `re.MULTILINE`, or inline as `(?i)`.
- Using the same pattern many times? Compile it once: `DATE = re.compile(r"...")`, then `DATE.findall(text)`.
- **Prefer string methods** when they're enough: `in`, `startswith`, `split`, `replace` and `isdigit` are clearer than regex.

## JS → Python

| JS | Python |
|---|---|
| `/\d+/.test(s)` | `re.search(r"\d+", s) is not None` |
| `s.match(/(\d+)/)[1]` | `re.search(r"(\d+)", s).group(1)` |
| `s.match(/\d+/g)` | `re.findall(r"\d+", s)` |
| `s.replace(/\s+/g, " ")` | `re.sub(r"\s+", " ", s)` (replaces all by default) |
| `/^...$/.test(s)` | `re.fullmatch(r"...", s)` |
| `/abc/i` | `re.search(r"abc", s, re.I)` |
| `(?<year>\d{4})` | `(?P<year>\d{4})` |

## Examples

[▶ examples/regex_tour.py](examples/regex_tour.py)

## Common mistakes

- **Forgetting the `r` prefix.** `"\b"` is a backspace character, not a word boundary. Always write `r"\b"`.
- **Using `re.match` for validation.** It anchors only at the **start**: `re.match(r"\d+", "12abc")` succeeds. Use `re.fullmatch`.
- **Calling `.group()` on `None`.** `re.search` returns `None` when nothing matches, which gives `AttributeError: 'NoneType' object has no attribute 'group'`. Check with `if m:` first.
- **`findall` with groups returns only the groups.** That's often a surprise. Use `(?:...)` for groups you don't want captured.
- **Validating emails with regex** (or parsing HTML). Keep regex for simple, well-defined shapes.

## Teach it

- Show the JS version and the Python version of the same regex. The pattern is identical, only the call changes, so JS developers already know 90% of it.
- Live-debug the `"\b"` vs `r"\b"` bug. It's the one everyone hits.
- Extract all dates from a log line with `findall` and groups, then turn them into ints. It's real-world in 2 minutes.
