"""Exercise 2 · Log the traceback, not just the message

`load_settings(text)` parses JSON settings. When the text isn't valid
JSON it must not crash the app: log at ERROR *with the traceback* using
logger.exception("bad settings, using defaults (%d chars)", len(text))
and return DEFAULTS (a copy, so callers can't change DEFAULTS).

For valid JSON return DEFAULTS merged with the parsed dict (parsed values
win). Use the module-level `logger` below.
"""

import json
import logging

logger = logging.getLogger(__name__)

DEFAULTS = {"theme": "light", "font_size": 14}


def load_settings(text):
    # TODO
    pass
