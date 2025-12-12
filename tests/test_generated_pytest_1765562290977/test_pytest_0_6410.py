
import pytest
from src.order_system import User, Inventory, PaymentService, OrderProcessor


def test_user_discount_rate_vip():
    user = User(user_id=1, is_vip=True)
    assert user.discount_rate() == 0.2

def test_user_discount_rate_non_vip():
    user = User(user_id=1, is_vip=False)
    assert user.discount_rate() == 0.0
