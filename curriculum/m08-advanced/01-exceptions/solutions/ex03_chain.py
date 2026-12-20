"""Exercise 3 · Translate errors with `raise ... from`"""


class ConfigError(Exception):
    pass


def get_setting(config, key):
    try:
        raw = config[key]
    except KeyError as err:
        raise ConfigError(f"missing setting: {key}") from err
    try:
        return int(raw)
    except ValueError as err:
        raise ConfigError(f"setting {key} must be an integer") from err
