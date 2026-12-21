"""Exercise 3 · Configure once, from an env var

Write `setup_logging(stream=None)` for an app whose loggers live under
"app" (e.g. getLogger("app.db")). It configures getLogger("app"):

  - level from the LOG_LEVEL env var, any case ("debug", "WARNING"),
    default "INFO"; an unknown name raises
    ValueError("unknown log level: 'LOUD'")
  - exactly ONE StreamHandler writing to `stream` (sys.stderr when None),
    with the format FORMAT below. Calling setup_logging again must not
    add a second handler: remove the old ones first.
  - returns the "app" logger

Hint: logging.getLevelNamesMapping() maps "DEBUG" -> 10 and so on.
"""

import logging
import os
import sys

FORMAT = "%(levelname)s %(name)s: %(message)s"


def setup_logging(stream=None):
    # TODO
    pass
