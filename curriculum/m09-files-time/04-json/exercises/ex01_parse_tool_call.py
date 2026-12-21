"""Exercise 1 · Parse an LLM tool call

LLM APIs send tool-call arguments as a JSON *string*. Write
`parse_tool_call(raw)` that takes a JSON string like

    '{"name": "get_weather", "arguments": "{\\"city\\": \\"Dhaka\\", \\"units\\": \\"metric\\"}"}'

and returns a tuple `(name, arguments_dict)`. Note that "arguments" is itself
a JSON string inside the JSON, so it needs a second parse.

    -> ("get_weather", {"city": "Dhaka", "units": "metric"})

If either level is not valid JSON, or "name" is missing, raise ValueError.
(Hint: json.JSONDecodeError is already a ValueError, and a missing key is a KeyError.)
"""

import json


def parse_tool_call(raw):
    # TODO
    pass
