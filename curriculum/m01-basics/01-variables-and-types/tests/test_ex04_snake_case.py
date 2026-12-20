import inspect

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_snake_case")


def test_renamed_functions_exist():
    assert hasattr(ex, "get_full_name"), "rename getFullName -> get_full_name"
    assert hasattr(ex, "is_adult"), "rename isAdult -> is_adult"
    assert not hasattr(ex, "getFullName") and not hasattr(ex, "isAdult")


def test_behaviour_unchanged():
    assert ex.get_full_name("Ada", "Lovelace") == "Ada Lovelace"
    assert ex.is_adult(18) is True
    assert ex.is_adult(17) is False


def test_parameters_are_snake_case():
    params = list(inspect.signature(ex.get_full_name).parameters)
    params += list(inspect.signature(ex.is_adult).parameters)
    assert all(p == p.lower() for p in params), f"parameters should be snake_case: {params}"
