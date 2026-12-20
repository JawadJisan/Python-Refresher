"""Exercise 3 · Translate errors with `raise ... from`

Write `ConfigError(Exception)` and `get_setting(config, key)` that returns
int(config[key]). Translate the low-level failures into ConfigError while
keeping the original as the cause:

    missing key   -> ConfigError(f"missing setting: {key}")   from the KeyError
    not a number  -> ConfigError(f"setting {key} must be an integer") from the ValueError
"""


def get_setting(config, key):
    # TODO
    pass
