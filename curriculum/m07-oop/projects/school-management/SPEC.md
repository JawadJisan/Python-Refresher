---
title: School management
summary: Rebuild the original school.py the clean way. Dataclasses for people, a School class that enrolls and hires, custom errors, and a __str__ report that returns text instead of printing it.
runtime: browser
skills: [classes, dataclasses, inheritance, __str__/__repr__, class attributes, raising errors]
---

## Goal

The original `classobj__school.py` works, but its `__repr__` prints, `enroll` returns error strings, and ids come from `len(...)`. Rebuild it with everything from M7.

## Requirements

1. `@dataclass class Person` has `name: str` and `id: int`. Two subclasses add one field each:
   - `Student(Person)` adds `level: int`
   - `Teacher(Person)` adds `subject: str`

   Each also has a `describe()` method that returns:
   - `Student #1: Pritha (class 9)`
   - `Teacher #101: Tom (Data Structure)`
2. `EnrollmentError(Exception)` is a custom error for failed enrollments.
3. `School(name)`:
   - `FEE = 6500` is a **class attribute**, the minimum fee.
   - `students` and `teachers` are **per-school** lists.
   - `enroll(name, fee, level)` returns the new `Student`, or raises `EnrollmentError(f"{name} paid {fee}, but the fee is 6500")` if the fee is too low. Student ids are 1, 2, 3… per school, and a failed enrollment doesn't use up an id.
   - `change(fee)` returns `fee - School.FEE` (the change to give back).
   - `hire(name, subject)` returns the new `Teacher`, with ids 101, 102…
   - `find(person_id)` returns the student or teacher with that id, or raises `KeyError`.
   - `len(school)` is the number of students.
   - `str(school)` returns the report (see below) and **never prints**.
   - `repr(school)` returns `School('Phitron', 2 students, 1 teachers)`.
4. `main()` builds the example school from the original file, prints the report, and prints `Error: ...` for Partha's failed enrollment.

## Report format

```text
Welcome to Phitron
------- Teachers -------
Teacher #101: Tom Cruise (Data Structure)
------- Students -------
Student #1: Pritha (class 9)
Student #2: Jobayer (class 10)
```

An empty section shows `(none)`.

## Stretch goals

- A `Course` class with a teacher and enrolled students (composition).
- Save and load the school as JSON with `dataclasses.asdict` (M9).
- `sorted(school.students, key=...)` by level, then name.
