"""Exercise 2 · Stream and filter lines lazily

Write a generator `parse_log(lines)` that takes any iterable of text lines
like "2026-12-20 ERROR disk full" and yields dicts
{"date": ..., "level": ..., "message": ...}, skipping blank lines and lines
starting with "#".

Then `errors(lines)` yields only the messages of ERROR records, built on
parse_log (a generator pipeline: no lists in between).
"""


def parse_log(lines):
    # TODO
    pass


def errors(lines):
    # TODO
    pass
