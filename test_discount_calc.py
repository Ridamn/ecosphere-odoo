
from discount_calc import average_discount


def test_average_discount_empty():
    assert average_discount([]) == 0.0


def test_average_discount_values():
    assert average_discount([10.0, 20.0]) == 15.0
