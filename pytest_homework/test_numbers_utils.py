from numbers_utils import is_even


def test_is_even_positive_even_number():
    assert is_even(4) is True

def test_is_even_positive_odd_number():
    assert is_even(7) is False

def test_is_even_zero():
    assert is_even(0) is True

def test_is_even_smallest_positive_even_number():
    assert is_even(2) is True
