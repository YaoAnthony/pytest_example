
import pytest
from src.order_system import PaymentService, User


def test_payment_service_pay_success():
    payment_service = PaymentService()
    user = User(user_id=1, is_vip=False)
    assert payment_service.pay(user, 100.0) is True

def test_payment_service_pay_failure_negative_amount():
    payment_service = PaymentService()
    user = User(user_id=1, is_vip=False)
    assert payment_service.pay(user, -10.0) is False

def test_payment_service_pay_failure_invalid_user():
    payment_service = PaymentService()
    user = User(user_id=-1, is_vip=False)
    assert payment_service.pay(user, 100.0) is False
