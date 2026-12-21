"""Exercise 1 · Parse an LLM tool call"""

import json


def parse_tool_call(raw):
    call = json.loads(raw)
    try:
        name = call["name"]
    except KeyError:
        raise ValueError("tool call has no name") from None
    return name, json.loads(call.get("arguments") or "{}")
