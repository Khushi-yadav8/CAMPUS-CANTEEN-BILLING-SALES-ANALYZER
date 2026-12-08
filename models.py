# models.py - Unit 3: Classes, Encapsulation, Inheritance, Polymorphism & Custom Exceptions

class InvalidQuantityError(Exception):
    """Custom exception raised when an order quantity is zero, negative, or exceeds stock."""
    pass


class MenuItem:
    """Base class representing a standard canteen item."""
    def __init__(self, item_id: str, name: str, category: str, base_price: float, stock: int = 50):
        self.item_id = item_id
        self.name = name
        self.category = category
        self._base_price = float(base_price)   # Encapsulated attribute
        self._stock = int(stock)               # Encapsulated attribute

    @property
    def price(self) -> float:
        return self._base_price

    @property
    def stock(self) -> int:
        return self._stock

    def reduce_stock(self, qty: int):
        if qty <= 0:
            raise InvalidQuantityError("Quantity must be greater than zero.")
        if qty > self._stock:
            raise InvalidQuantityError(f"Only {self._stock} units of {self.name} available.")
        self._stock -= qty

    def calculate_price(self, qty: int) -> float:
        """Standard pricing method (overridden in child class)."""
        return round(self._base_price * qty, 2)

    def to_dict(self) -> dict:
        return {
            "item_id": self.item_id,
            "name": self.name,
            "category": self.category,
            "base_price": self._base_price,
            "stock": self._stock,
            "is_combo": False
        }


class ComboItem(MenuItem):
    """Child class demonstrating Inheritance & Polymorphism with combo discount."""
    def __init__(self, item_id: str, name: str, category: str, base_price: float, stock: int = 50, discount_pct: float = 10.0):
        super().__init__(item_id, name, category, base_price, stock)
        self.discount_pct = discount_pct

    def calculate_price(self, qty: int) -> float:
        """Polymorphic override: applies combo discount automatically."""
        raw_total = self._base_price * qty
        discount = raw_total * (self.discount_pct / 100.0)
        return round(raw_total - discount, 2)

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["is_combo"] = True
        data["discount_pct"] = self.discount_pct
        return data


class Order:
    """Manages a customer's shopping cart as a dictionary {item_id: qty}."""
    def __init__(self, order_id: str, customer_name: str, timestamp: str):
        self.order_id = order_id
        self.customer_name = customer_name
        self.timestamp = timestamp
        self.cart = {}  # Dictionary mapping item_id -> quantity

    def add_item(self, menu_item: MenuItem, qty: int):
        menu_item.reduce_stock(qty)
        self.cart[menu_item.item_id] = self.cart.get(menu_item.item_id, 0) + qty


class Bill:
    """Computes itemized totals, GST, and formats the final receipt."""
    GST_RATE = 0.05  # 5% Canteen GST

    def __init__(self, order: Order, menu_lookup: dict):
        self.order = order
        self.menu_lookup = menu_lookup

    def get_line_items(self) -> list:
        # List comprehension building itemized billing rows
        return [
            (
                item_id,
                self.menu_lookup[item_id].name,
                self.menu_lookup[item_id].category,
                qty,
                self.menu_lookup[item_id].calculate_price(qty)
            )
            for item_id, qty in self.order.cart.items()
        ]

    def generate_receipt(self) -> tuple:
        """Returns a tuple: (formatted_receipt_str, subtotal, gst, grand_total)."""
        lines = self.get_line_items()
        subtotal = round(sum(row[4] for row in lines), 2)
        gst = round(subtotal * self.GST_RATE, 2)
        grand_total = round(subtotal + gst, 2)

        receipt = [
            "\n" + "=" * 48,
            f"        CAMPUS CANTEEN TAX INVOICE",
            "=" * 48,
            f"Order ID : {self.order.order_id}   Date: {self.order.timestamp}",
            f"Customer : {self.order.customer_name}",
            "-" * 48,
            f"{'Item':<22} {'Qty':>4} {'Amount (Rs)':>18}",
            "-" * 48
        ]
        for _, name, _, qty, amt in lines:
            receipt.append(f"{name:<22} {qty:>4} {amt:>18.2f}")
        receipt.extend([
            "-" * 48,
            f"{'Subtotal:':<28} Rs. {subtotal:>12.2f}",
            f"{'GST (5%):':<28} Rs. {gst:>12.2f}",
            f"{'GRAND TOTAL:':<28} Rs. {grand_total:>12.2f}",
            "=" * 48 + "\n"
        ])
        return "\n".join(receipt), subtotal, gst, grand_total
