import pytest


def square(n):
    return n * n

@pytest.mark.parametrize(
    "number",
    [2, 5, -3]
)

def test_square(number):
    assert square(number) == number * number
