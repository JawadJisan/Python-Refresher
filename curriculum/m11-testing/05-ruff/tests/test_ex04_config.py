import tomllib

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_config")


@pytest.fixture
def ruff():
    return tomllib.loads(ex.PYPROJECT)["tool"]["ruff"]


def test_basics(ruff):
    assert ruff.get("line-length") == 100
    assert ruff.get("target-version") == "py314"


def test_rule_families(ruff):
    assert sorted(ruff.get("lint", {}).get("select", [])) == ["B", "E", "F", "I", "UP", "W"]


def test_per_file_ignores(ruff):
    assert ruff.get("lint", {}).get("per-file-ignores") == {"tests/**": ["E501"]}


def test_format(ruff):
    assert ruff.get("format") == {"quote-style": "double"}
