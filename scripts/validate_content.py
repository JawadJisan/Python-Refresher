"""Check that every lesson and project in curriculum/ has all its required parts.

Run:  uv run python scripts/validate_content.py
Exit code 1 (with a list of problems) if anything is missing.

Lesson contract (curriculum/mNN-slug/NN-lesson-slug/):
  lesson.md      frontmatter: title, summary, runtime (browser|local), optional packages, originals,
                 and for the concept map: requires (prerequisite ids), optional demo, map_example
                 runnable example embeds: a line like  [▶ examples/hello.py](examples/hello.py)
                 sections: ## The idea, ## JS → Python, ## Examples, ## Common mistakes, ## Teach it
  examples/      at least one .py file
  exercises/     3-5 exNN_*.py starters, each with solutions/<same>.py and tests/test_<same>.py
  quiz.yaml      5-10 questions (types: mcq, output, short)

Project contract (curriculum/mNN-slug/projects/<slug>/):
  SPEC.md (frontmatter: title, summary, runtime), GUIDE.md, starter/, solution/, tests/

Reference modules (module.yaml has `kind: reference`, e.g. the PyQt5 module) are code + docs to
run locally: exercises and project tests are optional there, everything else still applies.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CURRICULUM = ROOT / "curriculum"

LESSON_SECTIONS = ["The idea", "JS → Python", "Examples", "Common mistakes", "Teach it"]
QUIZ_TYPES = {"mcq", "output", "short"}
RUNTIMES = {"browser", "local"}
DEMOS = {"slice", "for", "recursion", "decorator", "generator"}

problems: list[str] = []


def problem(path: Path, msg: str) -> None:
    problems.append(f"{path.relative_to(ROOT).as_posix()}: {msg}")


def frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        problem(path, "missing YAML frontmatter")
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def check_meta(path: Path, meta: dict) -> None:
    for key in ("title", "summary", "runtime"):
        if not meta.get(key):
            problem(path, f"frontmatter missing '{key}'")
    for key in ("runtime", "exercise_runtime"):
        if meta.get(key) and meta[key] not in RUNTIMES:
            problem(path, f"{key} must be one of {sorted(RUNTIMES)}")


def check_quiz(path: Path) -> None:
    if not path.exists():
        problem(path, "missing")
        return
    text = path.read_text(encoding="utf-8")
    # The site parses YAML with the stricter JS `yaml` package, which rejects an unquoted
    # value containing ": " (PyYAML lets some through). Catch it here first.
    for n, line in enumerate(text.splitlines(), 1):
        m = re.match(r"\s*-?\s*(\w+): (.*)$", line)
        if m and m.group(2)[:1] not in ("'", '"', "|", ">", "[", "{") and ": " in m.group(2):
            problem(path, f"line {n}: quote the value of '{m.group(1)}' (it contains ': ')")
    try:
        data = yaml.safe_load(text) or {}
    except yaml.YAMLError as err:
        mark = getattr(err, "problem_mark", None)
        where = f" (line {mark.line + 1})" if mark else ""
        hint = "quote values containing ': ' or starting with a backtick"
        problem(path, f"invalid YAML{where}: {hint}")
        return
    qs = data.get("questions") or []
    if not 5 <= len(qs) <= 10:
        problem(path, f"needs 5-10 questions, has {len(qs)}")
    for i, q in enumerate(qs, 1):
        t = q.get("type")
        if t not in QUIZ_TYPES:
            problem(path, f"Q{i}: type must be one of {sorted(QUIZ_TYPES)}")
            continue
        if not q.get("q") or "answer" not in q or not q.get("explain"):
            problem(path, f"Q{i}: needs q, answer and explain")
        if t == "mcq":
            choices = q.get("choices") or []
            if len(choices) < 2 or not isinstance(q.get("answer"), int):
                problem(path, f"Q{i}: mcq needs choices and an integer answer index")
            elif not 0 <= q["answer"] < len(choices):
                problem(path, f"Q{i}: answer index out of range")
        if t == "output" and not q.get("code"):
            problem(path, f"Q{i}: output question needs code")


def check_lesson(lesson: Path, reference: bool = False) -> None:
    md = lesson / "lesson.md"
    if not md.exists():
        problem(lesson, "missing lesson.md")
        return
    meta, body = frontmatter(md)
    check_meta(md, meta)
    # Concept-map keys (scripts/build_concepts.py); ids are checked in tests/test_concepts.py
    requires = meta.get("requires", [])
    if not isinstance(requires, list) or not all(isinstance(r, str) for r in requires):
        problem(md, "'requires' must be a list of concept ids like functions/def-and-return")
    if meta.get("demo") and meta["demo"] not in DEMOS:
        problem(md, f"demo must be one of {sorted(DEMOS)}")
    if meta.get("map_example") and not (lesson / meta["map_example"]).exists():
        problem(md, f"map_example {meta['map_example']} does not exist")
    headings = re.findall(r"^## (.+?)\s*$", body, re.M)
    for section in LESSON_SECTIONS:
        if section not in headings:
            problem(md, f"missing section '## {section}'")

    # Runnable embeds look like:  [▶ examples/hello.py](examples/hello.py)
    for ref in re.findall(r"^\[▶[^\]]*\]\(([^)]+)\)", body, re.M):
        if not (lesson / ref).exists():
            problem(md, f"embeds missing file {ref}")

    # rglob: examples/<folder>/ holds multi-file programs (main.py + its modules)
    examples = list((lesson / "examples").rglob("*.py"))
    if not examples:
        problem(lesson, "needs at least one examples/*.py")

    starters = sorted((lesson / "exercises").glob("ex*.py"))
    if not (reference and not starters) and not 3 <= len(starters) <= 5:
        problem(lesson, f"needs 3-5 exercises, has {len(starters)}")
    for starter in starters:
        name = starter.stem
        if not (lesson / "solutions" / f"{name}.py").exists():
            problem(starter, "no matching solution")
        if not (lesson / "tests" / f"test_{name}.py").exists():
            problem(starter, "no matching test")
        text = starter.read_text(encoding="utf-8")
        if not text.lstrip().startswith('"""'):
            problem(starter, "must start with a docstring (it is the exercise prompt)")

    check_quiz(lesson / "quiz.yaml")


def check_project(project: Path, reference: bool = False) -> None:
    spec = project / "SPEC.md"
    if spec.exists():
        meta, _ = frontmatter(spec)
        check_meta(spec, meta)
    else:
        problem(project, "missing SPEC.md")
    if not (project / "GUIDE.md").exists():
        problem(project, "missing GUIDE.md")
    for d in ("starter", "solution") if reference else ("starter", "solution", "tests"):
        if not (project / d).is_dir() or not any((project / d).iterdir()):
            problem(project, f"missing or empty {d}/")


def main() -> int:
    modules = sorted(p for p in CURRICULUM.iterdir() if p.is_dir())
    lessons = projects = 0
    for module in modules:
        meta_file = module / "module.yaml"
        if not meta_file.exists():
            # Modules that only hold originals so far are allowed while the course is built.
            if any(p.name != "originals" for p in module.iterdir()):
                problem(module, "missing module.yaml")
            continue
        meta = yaml.safe_load(meta_file.read_text(encoding="utf-8")) or {}
        for key in ("title", "summary"):
            if not meta.get(key):
                problem(meta_file, f"missing '{key}'")
        reference = meta.get("kind") == "reference"
        for lesson in sorted(p for p in module.iterdir() if re.match(r"\d\d-", p.name)):
            check_lesson(lesson, reference)
            lessons += 1
        for project in sorted((module / "projects").glob("*/")):
            check_project(project, reference)
            projects += 1

    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"OK: {lessons} lessons, {projects} projects checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
