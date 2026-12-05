
# Week 4 - Input Validation Functions


def validate_text(value, field_name):
    """Make sure a required text field is not empty."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} cannot be empty.")

    return value.strip()


def validate_price(price):
    """Make sure the product price is positive."""
    if isinstance(price, bool) or not isinstance(price, (int, float)):
        raise ValueError("Price must be a number.")

    if price <= 0:
        raise ValueError("Price must be greater than zero.")

    return float(price)


def validate_quantity(quantity, allow_zero=False):
    """Validate inventory or transaction quantities."""
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError("Quantity must be a whole number.")

    if allow_zero:
        if quantity < 0:
            raise ValueError("Inventory cannot be negative.")
    else:
        if quantity <= 0:
            raise ValueError("Transaction quantity must be positive.")

    return quantity


def add_product(products, sku, name, category,
                unit_price, quantity, low_stock_threshold):
    """Add a product after checking all required information."""

    sku = validate_text(sku, "SKU").upper()
    name = validate_text(name, "Name")
    category = validate_text(category, "Category")
    unit_price = validate_price(unit_price)
    quantity = validate_quantity(quantity, allow_zero=True)
    low_stock_threshold = validate_quantity(
        low_stock_threshold, allow_zero=True
    )

    if sku in products:
        raise ValueError("A product with that SKU already exists.")

    products[sku] = {
        "sku": sku,
        "name": name,
        "category": category,
        "unit_price": unit_price,
        "quantity": quantity,
        "low_stock_threshold": low_stock_threshold,
        "active": True
    }

    return products[sku]


def record_sale(products, sales, sku, quantity):
    """Record a sale without allowing inventory to become negative."""

    sku = validate_text(sku, "SKU").upper()
    quantity = validate_quantity(quantity)

    if sku not in products:
        raise ValueError("Product not found.")

    product = products[sku]

    if quantity > product["quantity"]:
        raise ValueError("Not enough inventory to complete this sale.")

    subtotal = product["unit_price"] * quantity

    # Only update inventory after every validation succeeds.
    product["quantity"] -= quantity

    sale = {
        "sku": sku,
        "name": product["name"],
        "quantity": quantity,
        "unit_price": product["unit_price"],
        "subtotal": round(subtotal, 2)
    }

    sales.append(sale)

    return sale
