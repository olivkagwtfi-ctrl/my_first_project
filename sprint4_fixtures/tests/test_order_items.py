import pytest


class Order:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)


@pytest.fixture
def order_with_items():
    order = Order()
    order.add_item("sword")
    order.add_item("shield")
    return order


def test_order_items(order_with_items):
    assert order_with_items.items == ["sword", "shield"]