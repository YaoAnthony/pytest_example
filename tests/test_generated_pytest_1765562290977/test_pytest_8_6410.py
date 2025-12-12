
import pytest
from src.order_system import OrderProcessor, Inventory, PaymentService, User


def test_order_processor_place_order_zero_quantity():
    inventory = Inventory(stock={'apple': 10})
    payment_service = PaymentService()
    order_processor = OrderProcessor(inventory, payment_service)
    user = User(user_id=1, is_vip=False)
    items = {'apple': (10.0, 0)}
    assert order_processor.place_order(user, items) is False
