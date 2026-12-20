"""Exercise 3 · A decorator with arguments

Write `retry(times, exceptions=(Exception,))`: a decorator factory. The
decorated function is called up to `times` times; if it raises one of
`exceptions`, try again. After the last failure, re-raise the last error.
Other exceptions are NOT retried.

    @retry(3, exceptions=(ConnectionError,))
    def fetch(): ...
"""

import functools


def retry(times, exceptions=(Exception,)):
    # TODO
    pass
