from pyrefresh_testing import load_exercise


def test_ids_increase():
    ex = load_exercise(__file__, "ex02_id_counter")  # fresh class each test
    a, b = ex.Ticket("bug"), ex.Ticket("feature")
    assert (a.id, b.id) == (1, 2)
    assert (a.title, b.title) == ("bug", "feature")
    assert ex.Ticket.next_id == 3


def test_counter_is_on_the_class():
    ex = load_exercise(__file__, "ex02_id_counter")
    ex.Ticket("x")
    assert "next_id" not in vars(ex.Ticket("y"))
