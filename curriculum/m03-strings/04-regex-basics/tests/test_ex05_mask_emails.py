from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex05_mask_emails")


def test_two_addresses():
    text = "Contact ada.l@example.com or bob@test.org"
    assert ex.mask_emails(text) == "Contact a***@example.com or b***@test.org"


def test_plus_addressing():
    assert ex.mask_emails("x+news@mail.io") == "x***@mail.io"


def test_no_email():
    assert ex.mask_emails("no at sign") == "no at sign"
