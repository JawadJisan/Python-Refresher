from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_pyproject")

PYPROJECT = """
[project]
name = "my-api"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["fastapi>=0.115", "Pydantic~=2.9", "httpx"]

[dependency-groups]
dev = ["pytest"]
"""


def test_project_info():
    assert ex.project_info(PYPROJECT) == {
        "name": "my-api",
        "python": ">=3.12",
        "dependencies": ["fastapi", "httpx", "pydantic"],
    }


def test_minimal():
    assert ex.project_info('[project]\nname = "x"\n') == {
        "name": "x",
        "python": "",
        "dependencies": [],
    }
