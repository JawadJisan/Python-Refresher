# School management: step by step

Test as you go: `uv run pytest curriculum/m07-oop/projects/school-management`

### Step 1 · People as dataclasses
```python
@dataclass
class Person:
    name: str
    id: int

@dataclass
class Student(Person):
    level: int
```
Child dataclasses add fields **after** the parent's, so `Student("Alia", 1, 10)` means name, id, level.

### Step 2 · A custom exception
`class EnrollmentError(Exception): pass` is all it takes. Raise it, and let `main()` catch it. That's better than returning `"not enough fee"`, which callers can mistake for success.

### Step 3 · The School
- `FEE = 6500` in the class body. It's the same for every school.
- `self.students = []` in `__init__`. It's different for every school (remember the shared-cart bug!).
- Ids: `len(self.students) + 1` works only because students are never removed. A per-school counter (`self._next_student_id`) is sturdier. Your choice.

### Step 4 · `__str__` builds a string
Collect the lines in a list and `"\n".join(lines)`. No `print` inside!

### Step 5 · `find`
Loop over `self.students + self.teachers`, or build a dict. Raise `KeyError(person_id)` when nothing matches.
