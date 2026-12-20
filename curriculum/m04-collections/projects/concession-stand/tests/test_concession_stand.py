from pyrefresh_testing import load_exercise

cs = load_exercise(__file__, "concession_stand")


def test_menu_contents():
    assert cs.MENU["popcorn"] == 3.00
    assert len(cs.MENU) == 6


def test_format_menu():
    lines = cs.format_menu({"popcorn": 3, "soda": 2.5}).split("\n")
    assert lines == ["Popcorn   $3.00", "Soda      $2.50"]


def test_add_to_order():
    order = []
    assert cs.add_to_order(order, " Popcorn ", cs.MENU) is True
    assert cs.add_to_order(order, "pizza", cs.MENU) is False
    assert order == ["popcorn"]


def test_total():
    assert cs.order_total(["popcorn", "soda", "popcorn"], cs.MENU) == 8.0
    assert cs.order_total([], cs.MENU) == 0


def test_receipt_counts_duplicates_in_first_seen_order():
    text = cs.receipt(["popcorn", "soda", "popcorn"], cs.MENU)
    assert text == "2 x Popcorn: $6.00\n1 x Soda: $2.00\nTotal: $8.00"


def test_receipt_empty():
    assert cs.receipt([], cs.MENU) == "Nothing ordered."


def test_main(monkeypatch, capsys):
    replies = iter(["popcorn", "Soda", "POPCORN", "pizza", "q"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    cs.main()
    out = capsys.readouterr().out
    assert out.startswith("Popcorn   $3.00\n")
    assert "Sorry, we don't have pizza.\n" in out
    assert out.endswith("2 x Popcorn: $6.00\n1 x Soda: $2.00\nTotal: $8.00\n")
