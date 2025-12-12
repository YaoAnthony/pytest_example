# order_system.py

class User:
    def __init__(self, user_id: int, is_vip: bool):
        self.user_id = user_id
        self.is_vip = is_vip

    def discount_rate(self) -> float:
        if self.is_vip:
            return 0.2
        return 0.0


class Inventory:
    def __init__(self, stock: dict):
        # stock: {item_name: quantity}
        self.stock = stock

    def has_stock(self, item: str, quantity: int) -> bool:
        return self.stock.get(item, 0) >= quantity

    def reduce_stock(self, item: str, quantity: int) -> None:
        if not self.has_stock(item, quantity):
            raise ValueError("Insufficient stock")
        self.stock[item] -= quantity


class PaymentService:
    def pay(self, user: User, amount: float) -> bool:
        # pay failed
        if amount <= 0:
            return False
        if user.user_id < 0:
            return False
        return True


class OrderProcessor:
    def __init__(self, inventory: Inventory, payment_service: PaymentService):
        self.inventory = inventory
        self.payment_service = payment_service

    def calculate_total(self, items: dict, user: User) -> float:
        """
        items: {item_name: price}
        """
        total = 0.0
        for item, price in items.items():
            if price < 0:
                continue
            total += price

        discount = user.discount_rate()
        return total * (1 - discount)

    def place_order(self, user: User, items: dict) -> bool:
        """
        items: {item_name: (price, quantity)}
        """
        # Step 1: 检查库存
        for item, (_, quantity) in items.items():
            if quantity <= 0:
                return False
            if not self.inventory.has_stock(item, quantity):
                return False

        # Step 2: 计算总价
        price_map = {}
        for item, (price, _) in items.items():
            price_map[item] = price

        total = self.calculate_total(price_map, user)

        # Step 3: 支付
        paid = self.payment_service.pay(user, total)
        if not paid:
            return False

        # Step 4: 扣库存（while loop）
        for item, (_, quantity) in items.items():
            count = quantity
            while count > 0:
                self.inventory.reduce_stock(item, 1)
                count -= 1

        return True
