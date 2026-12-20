# Python Refresher

Fast, hands-on Python refreshers for JS/TS developers heading into AI engineering, and a shareable
course for teaching. Every lesson is short and ends with something to *do*:

- **The idea** in a few paragraphs, plus a **JS → Python** comparison
- **Runnable examples** (locally, or in the browser playground)
- **3–5 exercises** with pytest tests and hidden reference solutions
- A **recall quiz**, **common mistakes**, and a **"teach it"** note for running it in class
- ⭐ **Projects** come with a spec, starter code, a step-by-step guide, tests and a solution

**Live playground: https://python-refresher-phi.vercel.app** (source in [`site/`](site/)). It runs all of
this in the browser with Pyodide, so students only need the link.

## Quick start

```bash
uv sync                      # creates .venv with Python 3.14 + pytest + ruff
uv run pytest curriculum/m01-basics            # check YOUR exercise code (fails until you solve them)
uv run pytest curriculum/m01-basics --solutions # check the reference solutions
uv run python curriculum/m01-basics/01-variables-and-types/examples/variables.py
uv run ruff check .          # lint
uv run python scripts/validate_content.py      # every lesson has all its parts
```

Work on an exercise: open `…/exercises/ex01_*.py`, read the docstring, replace the `TODO`, run its test.
Stuck? Peek at `…/solutions/`. Hit a confusing bug? Add it to [`stuck-log.md`](stuck-log.md); it
becomes a card on the playground's **Common pitfalls** page.

## Run the playground site

```bash
cd site
npm install
npm run dev                  # http://localhost:3000, content is read from ../curriculum
npm run build                # static build (what Vercel runs)
```

Edit any `lesson.md`, `quiz.yaml` or exercise and the site picks it up on reload. The first **Run**
downloads Pyodide (~10 MB, cached by the browser after that).

## Repo layout

```
curriculum/mNN-module/
  module.yaml                  title + summary
  NN-lesson/
    lesson.md                  explanation, JS → Python, examples, mistakes, teach-it
    examples/*.py              runnable demos
    exercises/exNN_*.py        your starter files (docstring = the task)
    solutions/exNN_*.py        reference answers
    tests/test_exNN_*.py       pytest tests (work for both, see pyrefresh_testing/)
    quiz.yaml                  recall questions
  projects/<name>/             SPEC.md, GUIDE.md, starter/, solution/, tests/
  originals/                   my original practice files, kept exactly as written
site/                          Next.js + Pyodide playground
stuck-log.md                   my pitfall journal → /pitfalls
```

## Topic map & progress

Tick items off as you go (the playground also tracks progress in your browser).
⭐ = project. *(+)* = added beyond the original plan.

### M0 · Setup *(+)*
- [ ] Running Python: REPL, scripts, `uv run`
- [ ] Reading tracebacks

### M1 · Basics
- [ ] Variables & types
- [ ] Type casting
- [ ] User input
- [ ] Arithmetic & the `math` module
- [ ] f-strings & format specifiers
- [ ] ⭐ Madlibs
- [ ] ⭐ Weight converter
- [ ] ⭐ Temperature converter

### M2 · Control flow
- [ ] if / elif / else
- [ ] Logical operators & truthiness
- [ ] Conditional expressions
- [ ] match-case
- [ ] while loops
- [ ] for loops & `range`
- [ ] Nested loops
- [ ] break / continue / loop `else`
- [ ] ⭐ Calculator
- [ ] ⭐ Compound interest calculator
- [ ] ⭐ Countdown timer

### M3 · Strings
- [ ] String methods
- [ ] Indexing & slicing
- [ ] String formatting
- [ ] Regex basics *(+)*
- [ ] ⭐ Encryption program

### M4 · Collections
- [ ] Lists
- [ ] Tuples
- [ ] Sets
- [ ] Dictionaries
- [ ] 2D collections
- [ ] Iterables: `enumerate`, `zip`, `sorted`
- [ ] Membership operators
- [ ] Comprehensions (list / dict / set)
- [ ] Unpacking
- [ ] `collections`: Counter, defaultdict *(+)*
- [ ] ⭐ Shopping cart
- [ ] ⭐ Quiz game
- [ ] ⭐ Concession stand

### M5 · Functions
- [ ] def & return
- [ ] Default & keyword arguments
- [ ] `*args` & `**kwargs`
- [ ] Scope (LEGB)
- [ ] Lambdas & `key=` functions
- [ ] The `random` module
- [ ] ⭐ Number guessing game
- [ ] ⭐ Rock paper scissors
- [ ] ⭐ Dice roller
- [ ] ⭐ Hangman
- [ ] ⭐ Slot machine

### M6 · Modules & program structure
- [ ] Imports
- [ ] Packages
- [ ] `if __name__ == "__main__"`
- [ ] venv, pip & uv
- [ ] Project layout
- [ ] ⭐ Banking program

### M7 · OOP
- [ ] Classes & objects
- [ ] Class variables
- [ ] Inheritance
- [ ] Multiple inheritance & MRO
- [ ] `super()`
- [ ] Polymorphism
- [ ] Duck typing
- [ ] Static & class methods
- [ ] Magic methods
- [ ] `@property`
- [ ] Dataclasses
- [ ] Abstract classes

### M8 · Advanced Python
- [ ] Decorators
- [ ] Iterators & generators
- [ ] Context managers
- [ ] Type hints
- [ ] Exceptions & custom exceptions

### M9 · Files & time
- [ ] Files & paths (`os`, `pathlib`)
- [ ] Text files
- [ ] CSV
- [ ] JSON
- [ ] Dates & times
- [ ] ⭐ Alarm clock

### M10 · Concurrency & web
- [ ] Threading
- [ ] async / await
- [ ] HTTP requests
- [ ] Working with JSON APIs
- [ ] Env vars & API keys *(+)*
- [ ] ⭐ Weather CLI

### M11 · Testing & quality
- [ ] pytest basics
- [ ] Fixtures, parametrize & monkeypatch
- [ ] Debugging
- [ ] Logging
- [ ] Linting with Ruff

### M12 · Backend bridge
- [ ] FastAPI intro
- [ ] Pydantic
- [ ] A small CRUD API
- [ ] Calling an LLM API from FastAPI *(+)*

### Optional · PyQt5 (run locally)
- [ ] Labels & images
- [ ] Layouts
- [ ] Buttons
- [ ] Checkboxes & radio buttons
- [ ] Line edits
- [ ] Styles
- [ ] ⭐ Digital clock
- [ ] ⭐ Stopwatch
- [ ] ⭐ Weather GUI
