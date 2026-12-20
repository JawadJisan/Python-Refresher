from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_multilevel")


def test_each_level():
    assert ex.Vehicle("Car", 10).describe() == "Car: 10"
    assert ex.Truck("Tata", 20, 5).describe() == "Tata: 20, carries 5t"


def test_full_chain():
    hilux = ex.PickupTruck("Hilux", 40000, 1, 5)
    assert hilux.describe() == "Hilux: 40000, carries 1t, seats 5"
    assert isinstance(hilux, ex.Vehicle)
    assert issubclass(ex.PickupTruck, ex.Truck)
