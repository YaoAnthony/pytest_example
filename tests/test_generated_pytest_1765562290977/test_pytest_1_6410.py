
import pytest
from src.order_system import Inventory


def test_inventory_has_stock_true():
    inventory = Inventory(stock={'apple': 10})
    assert inventory.has_stock('apple', 5) is True

def test_inventory_has_stock_false():
    inventory = Inventory(stock={'apple': 10})
    assert inventory.has_stock('apple', 15) is False
