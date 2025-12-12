
import pytest
from src.order_system import OrderProcessor, Inventory, PaymentService, User


def test_order_processor_calculate_total_no_discount():
    inventory = Inventory(stock={})
    payment_service = PaymentService()
    order_processor = OrderProcessor(inventory, payment_service)
    user = User(user_id=1, is_vip=False)
    items = {'apple': 10.0, 'banana': 5.0}
    assert order_processor.calculate_total(items, user) == 15.0

def test_order_processor_calculate_total_with_discount():
    inventory = Inventory(stock={})
    payment_service = PaymentService()
    order_processor = OrderProcessor(inventory, payment_service)
    user = User(user_id=1, is_vip=True)
    items = {'apple': 10.0, 'banana': 5.0}
    assert order_processor.calculate_total(items, user) == 12.0
