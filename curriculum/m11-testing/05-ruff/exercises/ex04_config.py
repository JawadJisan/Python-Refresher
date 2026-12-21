"""Exercise 4 · Write the Ruff config

Fill PYPROJECT with the TOML a new project would put in pyproject.toml:

  - [tool.ruff]: line-length 100, target-version "py314"
  - [tool.ruff.lint]: select the rule families E, F, W, I, B and UP
    (in any order)
  - [tool.ruff.lint.per-file-ignores]: in "tests/**", ignore E501
  - [tool.ruff.format]: quote-style "double"

The test parses it with tomllib, so it must be valid TOML.
"""

PYPROJECT = """
[tool.ruff]
# TODO
"""
