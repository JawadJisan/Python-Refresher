from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_make_user")


def test_defaults_and_cleanup():
    assert ex.make_user(" ada lovelace ", "ADA@X.IO") == {
        "name": "Ada Lovelace",
        "email": "ada@x.io",
        "role": "student",
        "active": True,
    }


def test_keyword_overrides():
    user = ex.make_user("bo", "bo@x.io", active=False, role="teacher")
    assert user["role"] == "teacher"
    assert user["active"] is False
