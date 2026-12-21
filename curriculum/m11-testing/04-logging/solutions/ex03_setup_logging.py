"""Exercise 3 · Configure once, from an env var"""

import logging
import os
import sys

FORMAT = "%(levelname)s %(name)s: %(message)s"


def setup_logging(stream=None):
    name = os.environ.get("LOG_LEVEL", "INFO").upper()
    levels = logging.getLevelNamesMapping()
    if name not in levels:
        raise ValueError(f"unknown log level: {name!r}")

    logger = logging.getLogger("app")
    logger.setLevel(levels[name])
    for old in list(logger.handlers):  # no duplicate output on a second call
        logger.removeHandler(old)
    handler = logging.StreamHandler(stream or sys.stderr)
    handler.setFormatter(logging.Formatter(FORMAT))
    logger.addHandler(handler)
    return logger
