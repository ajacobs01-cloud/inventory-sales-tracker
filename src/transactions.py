
from datetime import datetime


class Transaction:
    """Base class for inventory transactions."""

    def __init__(self, transaction_id, sku, product_name,
                 quantity, unit_price):
        if quantity <= 0:
            raise ValueError("Transaction quantity must be positive.")

        self.transaction_id = transaction_id
        self.sku = sku
        self.product_name = product_name
        self.quantity = quantity
        self.unit_price = unit_price
        self.subtotal = round(quantity * unit_price, 2)
        self.timestamp = datetime.now().isoformat(
            timespec="seconds"
        )

    def transaction_type(self):
        return "Transaction"

    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "type": self.transaction_type(),
            "sku": self.sku,
            "product_name": self.product_name,
            "quantity": self.quantity,
            "unit_price": self.unit_price,
            "subtotal": self.subtotal,
            "timestamp": self.timestamp
        }


class Sale(Transaction):
    """Represents a completed sale."""

    def transaction_type(self):
        return "Sale"


class Restock(Transaction):
    """Represents inventory being added."""

    def transaction_type(self):
        return "Restock"
