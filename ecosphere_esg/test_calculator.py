import pytest
from calculator import divide_bill

def test_divide_bill_valid():
    assert divide_bill(100.0, 4) == 25.0

def test_divide_bill_zero_people():
    with pytest.raises(ValueError):
        divide_bill(100.0, 0)
