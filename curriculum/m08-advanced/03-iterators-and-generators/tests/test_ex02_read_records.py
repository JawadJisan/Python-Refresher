import inspect

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_read_records")

LOG = [
    "# server log",
    "2026-12-20 INFO started",
    "",
    "2026-12-20 ERROR disk full",
    "2026-12-21 ERROR out of memory again",
]


def test_parse():
    records = list(ex.parse_log(LOG))
    assert records[0] == {"date": "2026-12-20", "level": "INFO", "message": "started"}
    assert len(records) == 3


def test_errors():
    assert list(ex.errors(LOG)) == ["disk full", "out of memory again"]


def test_lazy():
    assert inspect.isgeneratorfunction(ex.parse_log)
    assert inspect.isgeneratorfunction(ex.errors)

    def endless():
        while True:
            yield "2026-12-20 ERROR again"

    gen = ex.errors(endless())
    assert next(gen) == "again"  # works on an infinite stream
