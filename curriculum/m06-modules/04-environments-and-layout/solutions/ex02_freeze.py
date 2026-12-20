"""Exercise 2 · Read `pip freeze` output"""


def freeze_to_dict(text):
    packages = {}
    for line in text.splitlines():
        name, sep, version = line.strip().partition("==")
        if sep:
            packages[name.lower()] = version
    return packages


def outdated(installed, latest):
    return sorted(
        name for name, version in installed.items() if name in latest and latest[name] != version
    )
