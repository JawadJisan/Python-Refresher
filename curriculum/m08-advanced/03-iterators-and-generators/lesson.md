---
title: Iterators & generators
summary: How `for` really works, `yield` for lazy sequences, generator expressions, and itertools. Process a 10 GB log file with constant memory.
runtime: browser
requires: [control-flow/for-loops-and-range, oop/magic-methods]
demo: generator
---

## The idea

`for x in thing` calls `iter(thing)` to get an **iterator**, then calls `next()` on it until `StopIteration`. Anything that supports that protocol can be looped over.

The easy way to make one is a **generator function**, any function containing `yield`:

```python
def countdown(n):
    while n > 0:
        yield n          # hand back one value, then PAUSE here
        n -= 1

for i in countdown(3):   # 3, 2, 1
    print(i)
```

- Calling a generator function runs **nothing** yet. It returns a generator object. Each `next()` resumes it until the next `yield`.
- Generators are **lazy**: values are produced on demand, one at a time. That means constant memory for huge or infinite streams, like file lines, API pages or sensor readings.
- A generator can be consumed **only once**. Wrap it in `list()` if you need it twice.
- **Generator expressions** are lazy comprehensions: `sum(x * x for x in nums)`.
- `yield from other` delegates to another iterable.
- **`itertools`** is the toolbox:
  - `count()` and `cycle()` for infinite sequences
  - `islice()` to take the first n items
  - `chain()` to join iterables
  - `groupby()` and `batched()` for grouping and chunking
  - `pairwise()` and `accumulate()` for neighbours and running totals

## JS → Python

| JS | Python |
|---|---|
| `function* gen() { yield 1 }` | `def gen(): yield 1` |
| `gen.next().value` | `next(gen)` |
| `{ done: true }` | `StopIteration` (a `for` loop handles it) |
| `[Symbol.iterator]() { ... }` | `__iter__` (and `__next__`) |
| `yield* other` | `yield from other` |
| lazy chains need a library | `itertools` and generator expressions are built in |

## Examples

[▶ examples/generators.py](examples/generators.py)

## Common mistakes

- **Reusing an exhausted generator.** The second loop silently does nothing.
- **`return` instead of `yield`** in a loop stops after the first value.
- **`len(gen)` or `gen[0]`** raise TypeError. Generators have no length and no indexing. Use `list()` or `islice`.
- **Building a giant list** (`[process(line) for line in f]`) when a generator would stream the data.
- **Expecting code before the first `yield` to run at call time.** It runs on the first `next()`.

## Teach it

- Add a `print` inside a generator and call `next()` by hand. Students see the function pause and resume.
- Compare memory: `sum([x for x in range(10**7)])` vs `sum(x for x in range(10**7))`.
- Paginate a fake API with a generator that `yield from`s each page. That's the pattern behind most SDK "list all" methods.
