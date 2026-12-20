from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_slugify")


def test_punctuation():
    assert ex.slugify("Hello, World!") == "hello-world"


def test_spaces_and_dots():
    assert ex.slugify("  Python 3.14 is   out ") == "python-314-is-out"


def test_word_of_only_symbols_disappears():
    assert ex.slugify("Cats & Dogs") == "cats-dogs"


def test_unicode_letters_kept():
    assert ex.slugify("C'est déjà l'été") == "cest-déjà-lété"
