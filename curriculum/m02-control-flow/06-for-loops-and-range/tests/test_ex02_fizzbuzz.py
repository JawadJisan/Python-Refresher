from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_fizzbuzz")


def test_first_five():
    assert ex.fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]


def test_fifteen():
    result = ex.fizzbuzz(15)
    assert len(result) == 15
    assert result[-1] == "FizzBuzz"
    assert result[8] == "Fizz"


def test_empty():
    assert ex.fizzbuzz(0) == []
