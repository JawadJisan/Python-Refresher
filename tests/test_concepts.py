"""content/concepts.json (the /map page's data) must match the lessons and form a valid graph.

Fix a failure by editing the lesson's frontmatter (`requires:`, `demo:`, `map_example:`), then run
    uv run python scripts/build_concepts.py
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys

import pytest

from scripts import build_concepts as bc

DATA = json.loads(bc.OUTPUT.read_text(encoding="utf-8"))
CONCEPTS = {c["id"]: c for c in DATA["concepts"]}
NETWORK = re.compile(r"^\s*(?:import|from)\s+(?:requests|httpx|urllib)\b", re.M)


def test_file_is_up_to_date():
    fresh = bc.render(bc.build())
    current = bc.OUTPUT.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert current == fresh, (
        "content/concepts.json is stale: run  uv run python scripts/build_concepts.py"
    )


def test_every_lesson_has_a_concept():
    missing = [
        d.relative_to(bc.ROOT).as_posix()
        for d in bc.lesson_dirs()
        if bc.concept_id(d) not in CONCEPTS
    ]
    assert not missing, f"lessons missing from concepts.json: {missing}"


def test_every_concept_belongs_to_a_module():
    modules = {m["id"] for m in DATA["modules"]}
    orphans = [c["id"] for c in DATA["concepts"] if c["module"] not in modules]
    assert not orphans, f"concepts whose module is not in 'modules': {orphans}"


def test_prerequisites_exist():
    bad = [
        f"{c['id']} requires {p!r}"
        for c in DATA["concepts"]
        for p in c["prerequisites"]
        if p not in CONCEPTS or p == c["id"]
    ]
    assert not bad, "unknown or self-referencing prerequisites:\n  " + "\n  ".join(bad)


def find_cycle(graph: dict[str, list[str]]) -> list[str] | None:
    """Return one cycle as a path [a, b, ..., a], or None. Iterative DFS with colours."""
    state: dict[str, int] = {}  # 1 = on the current path, 2 = finished
    for start in graph:
        if state.get(start):
            continue
        path, stack = [start], [iter(graph[start])]
        state[start] = 1
        while stack:
            nxt = next(stack[-1], None)
            if nxt is None:
                state[path.pop()] = 2
                stack.pop()
            elif state.get(nxt) == 1:
                return path[path.index(nxt) :] + [nxt]
            elif not state.get(nxt) and nxt in graph:
                state[nxt] = 1
                path.append(nxt)
                stack.append(iter(graph[nxt]))
    return None


def test_find_cycle_detects_cycles():
    assert find_cycle({"a": ["b"], "b": ["c"], "c": []}) is None
    assert find_cycle({"a": ["b"], "b": ["c"], "c": ["a"]}) == ["a", "b", "c", "a"]


def test_prerequisites_have_no_cycles():
    cycle = find_cycle({cid: c["prerequisites"] for cid, c in CONCEPTS.items()})
    assert cycle is None, "prerequisites form a cycle: " + " -> ".join(cycle or [])


def test_demos_are_known():
    bad = {c["id"]: c["demo"] for c in DATA["concepts"] if c["demo"] and c["demo"] not in bc.DEMOS}
    assert not bad, f"unknown demo names (use one of {sorted(bc.DEMOS)}): {bad}"


RUNNABLE = [
    c
    for c in DATA["concepts"]
    if c["runnable"] and not bc.uses_input(c["code"]) and not NETWORK.search(c["code"])
]


@pytest.mark.parametrize("concept", RUNNABLE, ids=[c["id"] for c in RUNNABLE])
def test_map_example_runs(concept, tmp_path):
    """The code the map's Run button executes works in a real Python too."""
    for rel, code in {"main.py": concept["code"], **concept.get("files", {})}.items():
        target = tmp_path / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(code, encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "main.py"],
        cwd=tmp_path,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=10,
    )
    assert result.returncode == 0, f"{concept['id']} example failed:\n{result.stderr[-1500:]}"
