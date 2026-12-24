import pytest


@pytest.fixture(scope="function")
def shopping_cart():
    return []


def test_add_apple(shopping_cart):
    assert shopping_cart == []
    shopping_cart.append("apple")
    assert shopping_cart == ["apple"]


def test_add_banana(shopping_cart):
    assert shopping_cart == []
    shopping_cart.append("banana")
    assert shopping_cart == ["banana"]