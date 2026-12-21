"""Build content/concepts.json, the data behind the site's /map page, from curriculum/.

Run:  uv run python scripts/build_concepts.py           (rewrite the file)
      uv run python scripts/build_concepts.py --check   (exit 1 if the committed file is stale)

One concept per lesson. Its id is the lesson id the site uses for progress
("strings/indexing-and-slicing"), so a status set on the map and a lesson finished on its page
are the same thing.

Authored fields come from each lesson.md's frontmatter:
  requires:     [module/lesson, ...]  prerequisite concept ids (the map's arrows)
  demo:         slice | for | recursion | decorator | generator   (optional animated demo)
  map_example:  examples/foo.py      (optional: which example the map shows; default is the shortest
                                       top-level example that doesn't call input())
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CURRICULUM = ROOT / "curriculum"
OUTPUT = ROOT / "content" / "concepts.json"

DEMOS = {"slice", "for", "recursion", "decorator", "generator"}
# Module colours on the map's dark-blue stage, assigned in course order.
COLORS = [
    "#ffd43b",
    "#7ee0c3",
    "#ff9f80",
    "#a7c7ff",
    "#f7a8d8",
    "#c3e88d",
    "#ffcb6b",
    "#89ddff",
    "#d4b5ff",
    "#ffffff",
    "#ff8fa3",
    "#9be7ff",
    "#ffb86c",
]
USES_INPUT = re.compile(r"\binput\s*\(")


def strip_prefix(name: str) -> str:
    """'m01-basics' -> 'basics', '03-user-input' -> 'user-input' (same rule as the site)."""
    return re.sub(r"^[a-z]?\d+-", "", name)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def frontmatter(path: Path) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", read(path), re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def uses_input(code: str) -> bool:
    return bool(USES_INPUT.search(re.sub(r"#.*$", "", code, flags=re.M)))


def pick_example(lesson: Path, meta: dict) -> tuple[str, dict[str, str]]:
    """The example the map shows: (entry code, {relative path: code} of a multi-file program)."""
    examples = lesson / "examples"
    if meta.get("map_example"):
        return read(lesson / meta["map_example"]), {}
    singles = sorted(examples.glob("*.py"))
    plain = [p for p in singles if not uses_input(read(p))] or singles
    if plain:
        best = min(plain, key=lambda p: (len(read(p).splitlines()), p.name))
        return read(best), {}
    # Only multi-file programs (examples/<folder>/main.py + its modules)
    for folder in sorted(p for p in examples.iterdir() if (p / "main.py").exists()):
        files = {
            f.relative_to(folder).as_posix(): read(f)
            for f in sorted(folder.rglob("*.py"))
            if "__pycache__" not in f.parts and f != folder / "main.py"
        }
        return read(folder / "main.py"), files
    return "", {}


def lesson_dirs() -> list[Path]:
    """Every lesson folder in a module that has a module.yaml (what the site shows)."""
    out = []
    for module in sorted(p for p in CURRICULUM.iterdir() if (p / "module.yaml").exists()):
        out += sorted(
            p for p in module.iterdir() if re.match(r"\d\d-", p.name) and (p / "lesson.md").exists()
        )
    return out


def concept_id(lesson: Path) -> str:
    return f"{strip_prefix(lesson.parent.name)}/{strip_prefix(lesson.name)}"


def build() -> dict:
    modules, concepts = [], []
    module_dirs = sorted(p for p in CURRICULUM.iterdir() if (p / "module.yaml").exists())
    for i, module in enumerate(module_dirs):
        meta = yaml.safe_load(read(module / "module.yaml")) or {}
        optional = module.name.startswith("x") or bool(meta.get("optional"))
        number = int(re.search(r"\d+", module.name).group())
        slug = strip_prefix(module.name)
        modules.append(
            {
                "id": slug,
                "code": str(meta.get("code", "Extra")) if optional else f"M{number}",
                "title": str(meta.get("title", slug)),
                "color": COLORS[i % len(COLORS)],
            }
        )
    for lesson in lesson_dirs():
        meta = frontmatter(lesson / "lesson.md")
        cid = concept_id(lesson)
        href = f"/learn/{cid}"
        code, files = pick_example(lesson, meta)
        concept = {
            "id": cid,
            "title": str(meta.get("title", cid)),
            "module": strip_prefix(lesson.parent.name),
            "summary": str(meta.get("summary", "")),
            "prerequisites": [str(p) for p in meta.get("requires") or []],
            "code": code.rstrip("\n") + "\n" if code else "",
            "runnable": meta.get("runtime", "browser") == "browser" and bool(code),
            "packages": [str(p) for p in meta.get("packages") or []],
            "lesson": href,
            "quiz": f"{href}#quiz" if (lesson / "quiz.yaml").exists() else None,
            "demo": meta.get("demo"),
        }
        if files:
            concept["files"] = files
        concepts.append(concept)
    return {"modules": modules, "concepts": concepts}


def render(data: dict) -> str:
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    text = render(build())
    if "--check" in sys.argv:
        current = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
        if current.replace("\r\n", "\n") != text:
            name = OUTPUT.relative_to(ROOT).as_posix()
            print(f"{name} is stale: run  uv run python scripts/build_concepts.py")
            return 1
        print(f"OK: {OUTPUT.relative_to(ROOT).as_posix()} is up to date.")
        return 0
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8", newline="\n")
    count = len(json.loads(text)["concepts"])
    print(f"Wrote {count} concepts to {OUTPUT.relative_to(ROOT).as_posix()}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
