from uuid import uuid4
from transactions import Sale, Restock

from models import Product
from validation import (
    validate_price,
    validate_quantity,
    validate_text
)


def find_product(products, sku):
    """Find and return a product by SKU."""
    sku = validate_text(sku, "SKU").upper()
    return products.get(sku)


def search_products(products, search_term):
    """Find products using partial, case-insensitive name matching."""
    search_term = search_term.strip().casefold()

    if not search_term:
        return []

    return [
        product for product in products.values()
        if search_term in product.name.casefold()
    ]


def add_product(
    products, sku, name, category,
    unit_price, quantity, low_stock_threshold
):
    """Validate and add a new product."""
    sku = validate_text(sku, "SKU").upper()

    if sku in products:
        raise ValueError("A product with that SKU already exists.")

    product = Product(
        sku,
        name,
        category,
        unit_price,
        quantity,
        low_stock_threshold
    )

    products[product.sku] = product
    return product


def restock_product(products, sku, amount, transactions=None):
    product = find_product(products, sku)

    if product is None:
        raise KeyError(f"Product with SKU '{sku}' was not found.")

    product.restock(amount)

    transaction = Restock(
        str(uuid4()),
        product.sku,
        product.name,
        amount,
        product.unit_price
    )

    if transactions is not None:
        transactions.append(transaction)

    return transaction


def complete_sale(products, transactions, sku, quantity):
    product = find_product(products, sku)

    if product is None:
        raise KeyError(f"Product with SKU '{sku}' was not found.")

    sale_details = product.sell(quantity)

    transaction = Sale(
        str(uuid4()),
        product.sku,
        product.name,
        sale_details["quantity"],
        product.unit_price
    )

    transactions.append(transaction)

    return transaction


def update_product(
    products, sku, name=None, category=None,
    unit_price=None, low_stock_threshold=None
):
    """Validate and update product information."""
    product = find_product(products, sku)

    if product is None:
        raise KeyError(f"Product with SKU '{sku}' was not found.")

    # Validate every requested change before modifying the product.
    updated_name = (
        validate_text(name, "Name") if name is not None
        else product.name
    )
    updated_category = (
        validate_text(category, "Category") if category is not None
        else product.category
    )
    updated_price = (
        validate_price(unit_price) if unit_price is not None
        else product.unit_price
    )
    updated_threshold = (
        validate_quantity(low_stock_threshold, allow_zero=True)
        if low_stock_threshold is not None
        else product.low_stock_threshold
    )

    # Apply the changes only after all validation succeeds.
    product.name = updated_name
    product.category = updated_category
    product.unit_price = updated_price
    product.low_stock_threshold = updated_threshold

    return product
