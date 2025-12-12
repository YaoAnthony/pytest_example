
import pytest
from src.order_system import Inventory


def test_inventory_reduce_stock_success():
    inventory = Inventory(stock={'apple': 10})
    inventory.reduce_stock('apple', 5)
    assert inventory.stock['apple'] == 5

def test_inventory_reduce_stock_failure():
    inventory = Inventory(stock={'apple': 10})
    with pytest.raises(ValueError, match='Insufficient stock'):
        inventory.reduce_stock('apple', 15)
