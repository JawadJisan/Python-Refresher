"""Exercise 4 · JSON logs, one object per line

Servers log JSON so tools can search by field. Write `JsonFormatter`, a
logging.Formatter subclass whose format(record) returns json.dumps of:

    {"level": "INFO", "logger": "api", "message": "user 7 signed in"}

  - "message" is the final text: record.getMessage()
  - if the record has a `request_id` attribute (logger.info(...,
    extra={"request_id": "abc"}) adds one), include "request_id"
  - if the record has exc_info, include "error": the formatted traceback
    text (self.formatException(record.exc_info))

Keys in exactly that order: level, logger, message, request_id, error.
"""

import json
import logging


class JsonFormatter(logging.Formatter):
    # TODO: def format(self, record): ...
    pass
