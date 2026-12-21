"""Works, but Ruff finds a lot. Run: uv run ruff check messy.py --isolated --select E,F,B,UP"""
import os, sys
from typing import Dict, List, Optional


def add_score(name: str, score: int, scores: Dict[str, List[int]] = {}) -> Dict[str, List[int]]:
    scores.setdefault(name, []).append(score)
    return scores


def best(scores: Dict[str, List[int]], name: Optional[str] = None):
    unused = 42
    if name == None:
        return max(max(v) for v in scores.values())
    try:
        return max(scores[name])
    except:
        return None


print("best: %s" % best(add_score("ada", 90)))
