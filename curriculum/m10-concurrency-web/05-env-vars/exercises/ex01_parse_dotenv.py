"""Exercise 1 · Read a .env file

Write `parse_dotenv(text)` that turns .env file contents into a dict:

    # comment lines and blank lines are ignored
    API_KEY=sk-123
    export MODEL=claude-sonnet-5-5     <- an optional "export " prefix is allowed
    GREETING="hello world"           <- surrounding "double" or 'single' quotes are removed
    URL=postgres://u:p@host/db?x=1   <- only the FIRST "=" splits
    EMPTY=                           <- empty value -> ""

Strip whitespace around keys and values. Lines without "=" are ignored.
Later lines win if a key repeats.
"""


def parse_dotenv(text):
    # TODO: str.partition("=") is handy
    pass
