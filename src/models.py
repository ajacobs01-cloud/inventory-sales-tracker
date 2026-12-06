
from validation import validate_price, validate_quantity, validate_text


class Product:
    """Represent a product and manage its inventory."""

    def __init__(
        self, sku, name, category, unit_price,
        quantity, low_stock_threshold, active=True
    ):
        self.sku = validate_text(sku, "SKU").upper()
        self.name = validate_text(name, "Name")
        self.category = validate_text(category, "Category")
        self.unit_price = validate_price(unit_price)
        self.quantity = validate_quantity(quantity, allow_zero=True)
        self.low_stock_threshold = validate_quantity(
            low_stock_threshold, allow_zero=True
        )

        if not isinstance(active, bool):
            raise ValueError("Active status must be True or False.")

        self.active = active

    def restock(self, amount):
        """Increase inventory by a positive whole number."""
        if not self.active:
            raise ValueError("Cannot restock an inactive product.")

        amount = validate_quantity(amount)

        self.quantity += amount
        return self.quantity

    def sell(self, amount):
        """Sell a product and return its transaction details."""
        if not self.active:
            raise ValueError("Cannot sell an inactive product.")

        amount = validate_quantity(amount)

        if amount > self.quantity:
            raise ValueError("Not enough inventory to complete this sale.")

        subtotal = round(self.unit_price * amount, 2)
        self.quantity -= amount

        return {
            "sku": self.sku,
            "name": self.name,
            "quantity": amount,
            "unit_price": self.unit_price,
            "subtotal": subtotal
        }

    def is_low_stock(self):
        """Return True if inventory is at or below the threshold."""
        return self.quantity <= self.low_stock_threshold

    def to_dict(self):
        """Convert the product object into a dictionary."""
        return {
            "sku": self.sku,
            "name": self.name,
            "category": self.category,
            "unit_price": self.unit_price,
            "quantity": self.quantity,
            "low_stock_threshold": self.low_stock_threshold,
            "active": self.active
        }
