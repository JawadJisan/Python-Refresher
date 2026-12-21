---
title: 2D collections
summary: Grids as lists of lists, records as lists of dicts, the `[[0] * 3] * 3` trap, and transposing with `zip(*grid)`.
runtime: browser
requires: [collections/lists, control-flow/nested-loops]
---

## The idea

Collections nest freely. The two shapes you'll use constantly:

```python
grid = [[1, 2, 3],
        [4, 5, 6]]            # list of rows: grid[row][col]

users = [{"name": "Ada", "age": 36},
         {"name": "Bo", "age": 25}]   # list of records (like a JSON array)
```

- `grid[1][2]` is row 1, column 2 → `6`. `len(grid)` is the row count and `len(grid[0])` the column count.
- Loop rows, then cells: `for row in grid: for cell in row:`. Use `enumerate` when you need the coordinates.
- **Transpose** (rows ↔ columns) with `zip(*grid)` (more on `*` in lesson 8): `[list(col) for col in zip(*grid)]`.
- **The trap:** `[[0] * 3] * 3` creates **one** inner list referenced three times. Changing one cell changes the whole column. Build each row separately: `[[0] * 3 for _ in range(3)]`.
- Lists of dicts are how JSON looks once it's parsed. You'll see them again in M9 (files) and M10 (APIs).

## JS → Python

| JS | Python |
|---|---|
| `Array.from({length: 3}, () => Array(3).fill(0))` | `[[0] * 3 for _ in range(3)]` |
| `Array(3).fill(Array(3).fill(0))` (same trap!) | `[[0] * 3] * 3` (trap) |
| `grid[r][c]` | `grid[r][c]` |
| `grid[0].map((_, c) => grid.map(r => r[c]))` | `list(zip(*grid))` |
| `users.map(u => u.name)` | `[u["name"] for u in users]` |
| `grid.flat()` | `[x for row in grid for x in row]` |

## Examples

[▶ examples/grids.py](examples/grids.py)

[▶ examples/records.py](examples/records.py)

## Common mistakes

- **`[[0] * cols] * rows`.** All rows are the same object, so `grid[0][0] = 1` sets the first cell of every row.
- **Swapping row and column:** `grid[x][y]` vs `grid[y][x]`. Name your loop variables `row` and `col` (or `r` and `c`), not `i` and `j`.
- **Shallow copies:** `grid.copy()` copies the outer list only, and the rows are still shared. Use `[row[:] for row in grid]` or `copy.deepcopy(grid)`.
- **Ragged rows** (rows of different lengths) break `len(grid[0])` assumptions. Check them when the data comes from outside.

## Teach it

- Draw a 3×3 board on the board. `grid[1][2]` is "row 1, column 2" with zero-based counting.
- Demo the `* 3` trap with tic-tac-toe: one move places an X in three rows. Then fix it with a comprehension.
- Turn a list of user dicts into names, adults only, and an average age. It's the bread and butter of backend work.
