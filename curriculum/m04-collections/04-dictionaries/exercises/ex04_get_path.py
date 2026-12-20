"""Exercise 4 · Read a nested value

Config often arrives as nested dicts (parsed JSON). Write
`get_path(data, path, default=None)` that follows a dotted path and returns
the value, or default if any key along the way is missing.

    cfg = {"db": {"host": "localhost", "port": 5432}}
    get_path(cfg, "db.port")          -> 5432
    get_path(cfg, "db.user", "root")  -> "root"
    get_path(cfg, "cache.ttl")        -> None
"""


def get_path(data, path, default=None):
    # TODO
    pass
