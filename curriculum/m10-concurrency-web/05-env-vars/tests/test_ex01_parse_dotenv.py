from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_parse_dotenv")

TEXT = """
# secrets for local dev
API_KEY=sk-123

export MODEL = claude-sonnet-5-5
GREETING="hello world"
QUOTE='it''s'
URL=postgres://u:p@host/db?x=1
EMPTY=
not a setting
API_KEY=sk-456
"""


def test_parse():
    assert ex.parse_dotenv(TEXT) == {
        "API_KEY": "sk-456",
        "MODEL": "claude-sonnet-5-5",
        "GREETING": "hello world",
        "QUOTE": "it''s",
        "URL": "postgres://u:p@host/db?x=1",
        "EMPTY": "",
    }


def test_empty_text():
    assert ex.parse_dotenv("") == {}


def test_single_quote_char_is_not_stripped():
    assert ex.parse_dotenv('A="') == {"A": '"'}
