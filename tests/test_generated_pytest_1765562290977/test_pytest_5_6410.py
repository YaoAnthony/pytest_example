
import pytest
from src.order_system import OrderProcessor, Inventory, PaymentService, User


def test_order_processor_place_order_success():
    inventory = Inventory(stock={'apple': 10, 'banana': 10})
    payment_service = PaymentService()
    order_processor = OrderProcessor(inventory, payment_service)
    user = User(user_id=1, is_vip=False)
    items = {'apple': (10.0, 2), 'banana': (5.0, 3)}
    assert order_processor.place_order(user, items) is True
    assert inventory.stock['apple'] == 8
    assert inventory.stock['banana'] == 7
