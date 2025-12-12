# tests/test_main.py

from src.order_system import User, Inventory, PaymentService, OrderProcessor


def test_sanity_import():
    """
    Sanity check:
    - pytest can collect tests
    - imports are correctly resolved
    """
    user = User(user_id=1, is_vip=False)
    assert user.discount_rate() == 0.0


def test_basic_order_flow():
    """
    Minimal end-to-end test:
    - inventory check
    - payment
    - stock reduction
    """
    inventory = Inventory({"apple": 3})
    payment = PaymentService()
    processor = OrderProcessor(inventory, payment)

    user = User(user_id=1, is_vip=False)
    items = {"apple": (10.0, 2)}

    result = processor.place_order(user, items)

    assert result is True
    assert inventory.stock["apple"] == 1
