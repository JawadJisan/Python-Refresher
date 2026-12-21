---
title: Counter, defaultdict & deque
summary: The `collections` module's power tools. Counting in one line, grouping without `setdefault`, and a fast double-ended queue.
runtime: browser
requires: [collections/dictionaries]
---

## The idea

```python
from collections import Counter, defaultdict, deque, namedtuple
```

| Tool | What it is | Typical use |
|---|---|---|
| `Counter(iterable)` | a dict of item → count | word frequencies, votes, "most common" |
| `defaultdict(factory)` | a dict that creates missing values with `factory()` | grouping: `defaultdict(list)`; counting: `defaultdict(int)` |
| `deque(iterable, maxlen=n)` | a list-like queue with O(1) appends and pops at **both** ends | queues, "last N items", BFS |
| `namedtuple("Point", "x y")` | a tuple whose fields have names | lightweight records (dataclasses in M7 are usually nicer) |

- `Counter`:
  - `.most_common(3)` gives the top 3 as `(item, count)` pairs.
  - Counters can be added and subtracted: `c1 + c2`, `c1 - c2`.
  - A missing key reads as `0`, not KeyError.
- `defaultdict(list)` removes the "does the key exist yet?" dance: `groups[key].append(x)` just works. Convert it with `dict(groups)` before returning or printing.
- `deque`:
  - `appendleft()` and `popleft()` are fast, while `list.insert(0, x)` and `list.pop(0)` are O(n).
  - With `maxlen`, old items fall off the other end automatically.

## JS → Python

| JS | Python |
|---|---|
| `arr.reduce((m, x) => (m[x] = (m[x] ?? 0) + 1, m), {})` | `Counter(arr)` |
| `Object.groupBy(arr, f)` | `defaultdict(list)` + a loop |
| `queue.shift()` on an array (O(n)) | `dq.popleft()` (O(1)) |
| keep the last N: `arr.push(x); if (arr.length > n) arr.shift()` | `deque(maxlen=n)` + `append` |

## Examples

[▶ examples/collections_tour.py](examples/collections_tour.py)

## Common mistakes

- **`defaultdict(list())`.** The factory must be the function itself (`list`), not a call to it.
- **Reading a key on a defaultdict creates it.** Even `if groups["x"]:` inserts an empty list. Use `"x" in groups` to check.
- **Using `list.pop(0)` as a queue** in a loop over big data. Switch to `deque`.
- **Expecting `most_common()` ties in a particular order.** Equal counts keep insertion order.

## Teach it

- Count words three ways: a manual dict, `dict.get`, then `Counter(words).most_common(3)`. It ends with a one-liner.
- Group students by first letter of their name with `defaultdict(list)`, then show the `setdefault` version for comparison.
- A "recently viewed" list (last 3 pages) with `deque(maxlen=3)` maps directly onto a real feature students have built in JS.
