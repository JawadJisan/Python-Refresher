"""Exercise 2 · Log the traceback, not just the message"""

import json
import logging

logger = logging.getLogger(__name__)

DEFAULTS = {"theme": "light", "font_size": 14}


def load_settings(text):
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        logger.exception("bad settings, using defaults (%d chars)", len(text))
        return dict(DEFAULTS)
    return {**DEFAULTS, **parsed}
