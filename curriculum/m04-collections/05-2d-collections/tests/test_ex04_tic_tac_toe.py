from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_tic_tac_toe")


def board(*rows):
    return [list(r) for r in rows]


def test_column():
    assert ex.winner(board("XO ", "XO ", "X  ")) == "X"


def test_row():
    assert ex.winner(board("OOO", "X X", " X ")) == "O"


def test_diagonals():
    assert ex.winner(board("X O", " XO", "  X")) == "X"
    assert ex.winner(board("X O", " OX", "O  ")) == "O"


def test_no_winner():
    assert ex.winner(board("XOX", "XOO", "OXX")) is None
    assert ex.winner(board("   ", "   ", "   ")) is None
