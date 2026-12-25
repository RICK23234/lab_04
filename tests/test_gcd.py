import pytest
from algopack.errors import InvalidTypeError
from algopack.gcd import gcd_iterative, gcd_recursive


def test_gcd():
    assert gcd_iterative(48, 18) == 6
    assert gcd_recursive(48, 18) == 6


def test_coprime():
    assert gcd_iterative(7, 13) == 1
    assert gcd_recursive(7, 13) == 1


def test_zero():
    for gcd in [gcd_iterative, gcd_recursive]:
        assert gcd(10, 0) == 10
        assert gcd(0, 10) == 10
        assert gcd(0, 0) == 0


def test_negative():
    for gcd in [gcd_iterative, gcd_recursive]:
        assert gcd(-12, 8) == 4
        assert gcd(12, -8) == 4
        assert gcd(-12, -8) == 4


def test_equal():
    assert gcd_iterative(15, 15) == 15
    assert gcd_recursive(15, 15) == 15


def test_iterative_invalid_type_raises():
    with pytest.raises(InvalidTypeError):
        gcd_iterative(2.5, 4)

    with pytest.raises(InvalidTypeError):
        gcd_iterative(4, "5")
