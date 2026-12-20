"""Root pytest config: adds the ``--solutions`` flag (see pyrefresh_testing)."""

import os


def pytest_addoption(parser):
    parser.addoption(
        "--solutions",
        action="store_true",
        help="Run tests against the reference solutions instead of your exercise code.",
    )


def pytest_configure(config):
    if config.getoption("--solutions"):
        os.environ["PYREFRESH_SOLUTIONS"] = "1"
