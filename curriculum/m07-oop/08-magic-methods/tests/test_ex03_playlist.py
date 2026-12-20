from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_playlist")


def make():
    p = ex.Playlist("Road trip")
    for song in ["Africa", "Hey Jude", "Imagine"]:
        p.add(song)
    return p


def test_len_and_bool():
    assert len(make()) == 3
    assert not ex.Playlist("empty")


def test_contains_case_insensitive():
    assert "africa" in make()
    assert "Yesterday" not in make()


def test_indexing_and_slicing():
    p = make()
    assert p[0] == "Africa"
    assert p[-1] == "Imagine"
    assert p[:2] == ["Africa", "Hey Jude"]


def test_iterable_via_getitem():
    assert list(make()) == ["Africa", "Hey Jude", "Imagine"]


def test_repr():
    assert repr(make()) == "Playlist('Road trip', 3 songs)"
