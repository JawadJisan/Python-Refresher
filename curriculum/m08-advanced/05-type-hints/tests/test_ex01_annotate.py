from typing import get_type_hints

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_annotate")


def test_average_hints():
    assert get_type_hints(ex.average) == {"numbers": list[float], "return": float}


def test_find_user_hints():
    assert get_type_hints(ex.find_user) == {
        "users": dict[str, int],
        "name": str,
        "return": int | None,
    }


def test_split_name_hints():
    assert get_type_hints(ex.split_name) == {"full": str, "return": tuple[str, str]}


def test_still_works():
    assert ex.average([1, 2]) == 1.5
    assert ex.split_name("Ada Lovelace") == ("Ada", "Lovelace")
