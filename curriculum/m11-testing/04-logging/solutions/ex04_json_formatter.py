"""Exercise 4 · JSON logs, one object per line"""

import json
import logging


class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if hasattr(record, "request_id"):
            data["request_id"] = record.request_id
        if record.exc_info:
            data["error"] = self.formatException(record.exc_info)
        return json.dumps(data)
