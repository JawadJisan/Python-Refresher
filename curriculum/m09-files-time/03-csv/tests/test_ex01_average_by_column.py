import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_average_by_column")


@pytest.fixture
def scores(tmp_path):
    path = tmp_path / "scores.csv"
    path.write_text('name,score\n"Ada, Countess",95\nBo,\nCy,80\n', encoding="utf-8")
    return path


def test_average(scores):
    assert ex.column_average(scores, "score") == 87.5


def test_missing_column(scores):
    with pytest.raises(KeyError):
        ex.column_average(scores, "age")
